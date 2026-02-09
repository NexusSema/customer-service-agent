import { AlertTriangle } from 'lucide-react';

export function EscalationBanner() {
  return (
    <div className="mt-3 rounded-lg border border-orange-200 bg-orange-50 p-3">
      <div className="flex items-start gap-2">
        <AlertTriangle className="mt-0.5 h-5 w-5 flex-shrink-0 text-orange-600" />
        <div>
          <h4 className="font-medium text-orange-900">
            Connecting you with a specialist
          </h4>
          <p className="mt-1 text-sm text-orange-700">
            This question requires additional expertise. A specialist will assist you
            shortly.
          </p>
        </div>
      </div>
    </div>
  );
}
