import type { QueryRequest, SSEEvent, SSEStartEvent, SSEChunkEvent, SSEEndEvent, SSEErrorEvent } from '../types/api';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

export interface StreamCallbacks {
  onStart?: (conversationId: string) => void;
  onChunk?: (content: string) => void;
  onEnd?: (confidence: number, escalated: boolean, sources?: any[]) => void;
  onError?: (message: string) => void;
  onComplete?: () => void;
}

export class StreamingClient {
  private abortController: AbortController | null = null;

  async streamQuery(request: QueryRequest, callbacks: StreamCallbacks): Promise<void> {
    this.abortController = new AbortController();

    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/query/stream`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(request),
        signal: this.abortController.signal,
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        const errorMessage = errorData.detail || `HTTP error! status: ${response.status}`;
        callbacks.onError?.(errorMessage);
        return;
      }

      const reader = response.body?.getReader();
      if (!reader) {
        callbacks.onError?.('No response body');
        return;
      }

      const decoder = new TextDecoder();
      let buffer = '';

      while (true) {
        const { done, value } = await reader.read();

        if (done) {
          break;
        }

        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split('\n\n');
        buffer = lines.pop() || '';

        for (const line of lines) {
          if (line.trim() === '') continue;

          // Parse SSE format: "data: {...}"
          if (line.startsWith('data: ')) {
            const jsonStr = line.slice(6); // Remove "data: " prefix
            try {
              const event = JSON.parse(jsonStr) as SSEEvent;
              this.handleEvent(event, callbacks);
            } catch (e) {
              console.error('Failed to parse SSE event:', e, jsonStr);
            }
          }
        }
      }

      callbacks.onComplete?.();
    } catch (error: any) {
      if (error.name === 'AbortError') {
        console.log('Stream aborted by user');
      } else {
        console.error('Streaming error:', error);
        callbacks.onError?.(error.message || 'Streaming failed');
      }
    } finally {
      this.abortController = null;
    }
  }

  private handleEvent(event: SSEEvent, callbacks: StreamCallbacks): void {
    switch (event.type) {
      case 'start':
        callbacks.onStart?.((event as SSEStartEvent).conversation_id);
        break;
      case 'chunk':
        callbacks.onChunk?.((event as SSEChunkEvent).content);
        break;
      case 'end':
        const endEvent = event as SSEEndEvent;
        callbacks.onEnd?.(endEvent.confidence, endEvent.escalated, endEvent.sources);
        break;
      case 'error':
        callbacks.onError?.((event as SSEErrorEvent).message);
        break;
    }
  }

  close(): void {
    this.abortController?.abort();
  }
}
