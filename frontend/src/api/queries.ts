import { get, post } from './client';
import type { QueryRequest, QueryResponse, ConversationHistory, HealthStatus } from '../types/api';

export async function sendQuery(request: QueryRequest): Promise<QueryResponse> {
  return post<QueryResponse>('/api/v1/query', request);
}

export async function getConversation(conversationId: string): Promise<ConversationHistory> {
  return get<ConversationHistory>(`/api/v1/conversation/${conversationId}`);
}

export async function checkHealth(): Promise<HealthStatus> {
  return get<HealthStatus>('/health');
}
