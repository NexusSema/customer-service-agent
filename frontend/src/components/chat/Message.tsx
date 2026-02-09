import { Bot, User } from 'lucide-react';
import clsx from 'clsx';
import type { Message as MessageType } from '../../types/message';
import { MessageContent } from '../message/MessageContent';
import { CitationList } from '../message/CitationList';
import { ConfidenceBadge } from '../message/ConfidenceBadge';
import { EscalationBanner } from '../message/EscalationBanner';
import { formatTimestamp } from '../../utils/formatters';

interface MessageProps {
  message: MessageType;
}

export function Message({ message }: MessageProps) {
  const isUser = message.role === 'user';
  const isAssistant = message.role === 'assistant';
  const isStreaming = message.status === 'streaming';

  return (
    <div
      className={clsx('flex items-start gap-3', {
        'justify-end': isUser,
      })}
    >
      {isAssistant && (
        <div className="flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-primary-100">
          <Bot className="h-5 w-5 text-primary-600" />
        </div>
      )}

      <div
        className={clsx('max-w-[70%] rounded-lg px-4 py-3', {
          'bg-primary-600 text-white': isUser,
          'border border-gray-200 bg-white shadow-sm': isAssistant,
        })}
      >
        <MessageContent content={message.content} />

        {isAssistant && (
          <>
            {message.confidence !== undefined && (
              <div className="mt-2">
                <ConfidenceBadge confidence={message.confidence} />
              </div>
            )}

            {message.sources && message.sources.length > 0 && (
              <CitationList citations={message.sources} />
            )}

            {message.escalated && <EscalationBanner />}
          </>
        )}

        <div
          className={clsx('mt-2 text-xs', {
            'text-primary-200': isUser,
            'text-gray-500': isAssistant,
          })}
        >
          {formatTimestamp(message.timestamp)}
          {isStreaming && <span className="ml-2">•••</span>}
        </div>
      </div>

      {isUser && (
        <div className="flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-gray-200">
          <User className="h-5 w-5 text-gray-600" />
        </div>
      )}
    </div>
  );
}
