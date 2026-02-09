import { useChatStore } from '../store/chatStore';
import { useStreamingQuery } from './useStreamingQuery';

export function useChat() {
  const { messages, isStreaming, isLoading, error, clearMessages, reset } = useChatStore();
  const { sendQuery, cancelStream } = useStreamingQuery();

  const sendMessage = async (content: string) => {
    await sendQuery(content);
  };

  const clearChat = () => {
    clearMessages();
  };

  const resetChat = () => {
    reset();
  };

  return {
    messages,
    isStreaming,
    isLoading,
    error,
    sendMessage,
    cancelStream,
    clearChat,
    resetChat,
  };
}
