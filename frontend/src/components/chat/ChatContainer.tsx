import { useChat } from '../../hooks/useChat';
import { ChatHeader } from './ChatHeader';
import { ChatMessages } from './ChatMessages';
import { ChatInput } from './ChatInput';

export function ChatContainer() {
  const { messages, isStreaming, sendMessage, cancelStream, resetChat } = useChat();

  return (
    <div className="flex h-screen flex-col bg-gray-50">
      <ChatHeader onNewChat={resetChat} />
      <ChatMessages messages={messages} isStreaming={isStreaming} />
      <ChatInput
        onSend={sendMessage}
        onCancel={cancelStream}
        isStreaming={isStreaming}
      />
    </div>
  );
}
