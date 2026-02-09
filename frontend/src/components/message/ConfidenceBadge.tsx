import clsx from 'clsx';
import { formatConfidence, getConfidenceColor } from '../../utils/formatters';

interface ConfidenceBadgeProps {
  confidence: number;
}

export function ConfidenceBadge({ confidence }: ConfidenceBadgeProps) {
  // Only show confidence if >= 85%
  if (confidence < 0.85) return null;

  const color = getConfidenceColor(confidence);

  return (
    <span
      className={clsx(
        'inline-flex items-center rounded-full px-2 py-1 text-xs font-medium',
        {
          'bg-green-100 text-green-800': color === 'green',
          'bg-yellow-100 text-yellow-800': color === 'yellow',
          'bg-red-100 text-red-800': color === 'red',
        }
      )}
    >
      {formatConfidence(confidence)} confident
    </span>
  );
}
