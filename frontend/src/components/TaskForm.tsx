"use client";

import { useState, useRef, useEffect } from "react";

interface TaskFormProps {
  onSubmit: (title: string, description: string) => void;
  isLoading?: boolean;
}

export default function TaskForm({ onSubmit, isLoading }: TaskFormProps) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [isFocused, setIsFocused] = useState(false);
  const [showDescription, setShowDescription] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (inputRef.current) {
      inputRef.current.focus();
    }
  }, []);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (title.trim()) {
      onSubmit(title.trim(), description.trim());
      setTitle("");
      setDescription("");
      setShowDescription(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="mb-10" aria-label="Task creation form">
      <div
        className={`relative transition-all duration-500 ${
          isFocused ? "transform scale-[1.01]" : ""
        }`}
      >
        {/* Animated border gradient */}
        <div
          className={`absolute -inset-0.5 bg-gradient-to-r from-violet-500 via-fuchsia-500 to-pink-500 rounded-2xl opacity-0 transition-opacity duration-300 ${
            isFocused ? "opacity-100" : ""
          }`}
        />
        <div className="relative bg-white rounded-2xl shadow-lg shadow-violet-100/50">
          {/* Title input */}
          <div className="flex items-center">
            {/* Animated icon */}
            <div className="pl-5">
              <div
                className={`w-10 h-10 rounded-xl flex items-center justify-center transition-all duration-300 ${
                  isFocused
                    ? "bg-gradient-to-br from-violet-500 to-fuchsia-500 shadow-lg"
                    : "bg-gray-100"
                }`}
              >
                <svg
                  className={`w-5 h-5 transition-colors duration-300 ${
                    isFocused ? "text-white" : "text-gray-400"
                  }`}
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                  strokeWidth={2}
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    d="M12 4v16m8-8H4"
                  />
                </svg>
              </div>
            </div>

            <input
              ref={inputRef}
              type="text"
              value={title}
              onChange={(e) => {
                setTitle(e.target.value);
                if (e.target.value.length > 0 && !showDescription) {
                  setShowDescription(true);
                }
              }}
              onFocus={() => setIsFocused(true)}
              onBlur={() => setIsFocused(false)}
              placeholder="What needs to be done today?"
              disabled={isLoading}
              maxLength={255}
              aria-label="New task title"
              className="flex-grow px-4 py-4 bg-transparent text-gray-800 placeholder-gray-400 focus:outline-none text-base font-medium"
            />

            {/* Character count indicator */}
            {title.length > 0 && (
              <div className="pr-4">
                <span
                  className={`text-xs font-medium transition-colors duration-300 ${
                    title.length > 200 ? "text-orange-500" : "text-gray-400"
                  }`}
                >
                  {title.length}/255
                </span>
              </div>
            )}
          </div>

          {/* Description textarea */}
          <div
            className={`overflow-hidden transition-all duration-500 ${
              showDescription ? "max-h-32 opacity-100" : "max-h-0 opacity-0"
            }`}
          >
            <div className="px-5 pb-4 pt-2">
              <div className="relative">
                <div className="absolute top-3 left-0 pl-4 flex items-start pointer-events-none">
                  <svg
                    className="w-5 h-5 text-gray-300 mt-0.5"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                    strokeWidth={2}
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      d="M4 6h16M4 12h16M4 18h7"
                    />
                  </svg>
                </div>
                <textarea
                  value={description}
                  onChange={(e) => setDescription(e.target.value)}
                  placeholder="Add a description (optional)"
                  disabled={isLoading}
                  maxLength={1000}
                  rows={2}
                  aria-label="Task description"
                  className="w-full pl-12 pr-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent transition-all duration-300 text-sm resize-none placeholder-gray-400"
                />
              </div>
              {description.length > 0 && (
                <div className="text-right mt-2">
                  <span
                    className={`text-xs font-medium transition-colors duration-300 ${
                      description.length > 900
                        ? "text-orange-500"
                        : "text-gray-400"
                    }`}
                  >
                    {description.length}/1000
                  </span>
                </div>
              )}
            </div>
          </div>

          {/* Add button */}
          <div className="px-5 pb-4">
            <button
              type="submit"
              disabled={!title.trim() || isLoading}
              className="w-full py-3 bg-gradient-to-r from-violet-500 to-fuchsia-500 text-white font-semibold rounded-xl shadow-lg shadow-violet-200 hover:shadow-xl hover:shadow-violet-300 hover:scale-[1.02] active:scale-[0.98] disabled:opacity-50 disabled:hover:scale-100 disabled:cursor-not-allowed transition-all duration-300"
            >
              {isLoading ? (
                <span className="flex items-center justify-center gap-2">
                  <svg
                    className="animate-spin h-4 w-4"
                    fill="none"
                    viewBox="0 0 24 24"
                  >
                    <circle
                      className="opacity-25"
                      cx="12"
                      cy="12"
                      r="10"
                      stroke="currentColor"
                      strokeWidth="4"
                    />
                    <path
                      className="opacity-75"
                      fill="currentColor"
                      d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
                    />
                  </svg>
                  Adding...
                </span>
              ) : (
                <span className="flex items-center justify-center gap-1">
                  <svg
                    className="w-5 h-5"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                    strokeWidth={2}
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      d="M12 4v16m8-8H4"
                    />
                  </svg>
                  Add Task
                </span>
              )}
            </button>
          </div>
        </div>
      </div>

      {/* Helper text with animation */}
      <div
        className={`mt-3 flex items-center gap-2 text-sm text-gray-500 transition-all duration-300 ${
          isFocused ? "opacity-100 transform translate-y-0" : "opacity-70"
        }`}
      >
        <svg
          className="w-4 h-4"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
          strokeWidth={2}
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
          />
        </svg>
        Press Enter to add your task, or shift+Enter for description
      </div>
    </form>
  );
}
