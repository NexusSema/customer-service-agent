import { format, formatDistanceToNow } from 'date-fns';

export function formatTimestamp(date: Date): string {
  return format(date, 'HH:mm');
}

export function formatRelativeTime(date: Date): string {
  return formatDistanceToNow(date, { addSuffix: true });
}

export function formatConfidence(confidence: number): string {
  return `${Math.round(confidence * 100)}%`;
}

export function formatRelevanceScore(score: number): string {
  return `${Math.round(score * 100)}%`;
}

export function getConfidenceColor(confidence: number): string {
  if (confidence >= 0.85) return 'green';
  if (confidence >= 0.7) return 'yellow';
  return 'red';
}
