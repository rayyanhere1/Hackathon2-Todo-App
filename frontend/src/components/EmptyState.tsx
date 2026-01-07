"use client";

export default function EmptyState() {
  return (
    <div className="relative group">
      {/* Animated background blobs */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -left-40 w-80 h-80 bg-violet-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-float" />
        <div className="absolute -bottom-40 -right-40 w-80 h-80 bg-fuchsia-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-float-delayed" />
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-60 h-60 bg-pink-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-pulse" />
      </div>

      <div className="relative bg-white/80 backdrop-blur-xl rounded-3xl border border-gray-100 shadow-xl shadow-violet-100/50 p-12 text-center">
        {/* Custom Illustration */}
        <div className="relative inline-block mb-8">
          {/* Glow */}
          <div className="absolute inset-0 bg-gradient-to-r from-violet-400 to-fuchsia-400 rounded-full blur-2xl opacity-20 animate-pulse" />

          {/* Main illustration */}
          <div className="relative w-48 h-48">
            {/* Background circle */}
            <div className="absolute inset-0 bg-gradient-to-br from-violet-50 to-fuchsia-50 rounded-full" />

            {/* Floating checklist */}
            <svg
              className="absolute top-0 left-1/2 -translate-x-1/2 w-16 h-16 animate-bounce"
              viewBox="0 0 64 64"
              fill="none"
            >
              <rect x="8" y="12" width="48" height="44" rx="8" fill="white" stroke="#e5e7eb" strokeWidth="2" />
              <rect x="16" y="20" width="32" height="4" rx="2" fill="#f3f4f6" />
              <rect x="16" y="30" width="24" height="4" rx="2" fill="#f3f4f6" />
              <rect x="16" y="40" width="16" height="4" rx="2" fill="#f3f4f6" />

              {/* Checkmark */}
              <circle cx="44" cy="48" r="12" fill="#f0fdf4" stroke="#86efac" strokeWidth="2" />
              <path d="M40 48l3 3 5-5" stroke="#22c55e" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
            </svg>

            {/* Floating plus */}
            <div className="absolute top-4 right-0 animate-bounce" style={{ animationDelay: "0.2s" }}>
              <div className="w-10 h-10 bg-gradient-to-br from-violet-500 to-fuchsia-500 rounded-xl flex items-center justify-center shadow-lg shadow-violet-200">
                <svg className="w-5 h-5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth={3}>
                  <path strokeLinecap="round" strokeLinejoin="round" d="M12 4v16m8-8H4" />
                </svg>
              </div>
            </div>

            {/* Floating star */}
            <div className="absolute bottom-2 left-2 animate-pulse" style={{ animationDelay: "0.4s" }}>
              <svg className="w-6 h-6 text-amber-400" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z" />
              </svg>
            </div>

            {/* Floating dots */}
            <div className="absolute top-1/2 -right-2 animate-pulse" style={{ animationDelay: "0.6s" }}>
              <div className="w-3 h-3 bg-violet-300 rounded-full" />
            </div>
          </div>
        </div>

        {/* Text */}
        <h3 className="text-2xl font-bold bg-gradient-to-r from-violet-600 to-fuchsia-600 bg-clip-text text-transparent mb-3">
          Start Your Journey
        </h3>
        <p className="text-gray-500 text-lg max-w-sm mx-auto mb-6">
          Add your first task and watch your productivity soar!
        </p>

        {/* Quick tip */}
        <div className="inline-flex items-center gap-2 px-4 py-2 bg-violet-50 rounded-xl text-sm text-violet-700">
          <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          <span>Tip: Press Enter to add a task quickly</span>
        </div>

        {/* Decorative elements */}
        <div className="mt-8 flex justify-center gap-3">
          <div className="w-3 h-3 bg-violet-400 rounded-full animate-bounce" />
          <div className="w-3 h-3 bg-fuchsia-400 rounded-full animate-bounce" style={{ animationDelay: "0.1s" }} />
          <div className="w-3 h-3 bg-pink-400 rounded-full animate-bounce" style={{ animationDelay: "0.2s" }} />
        </div>
      </div>
    </div>
  );
}
