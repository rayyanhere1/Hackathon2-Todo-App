"use client";

import { useEffect, useState } from "react";
import { useRouter, usePathname } from "next/navigation";

interface AuthWrapperProps {
  children: React.ReactNode;
}

export default function AuthWrapper({ children }: AuthWrapperProps) {
  const router = useRouter();
  const pathname = usePathname();
  const [isAuthenticated, setIsAuthenticated] = useState<boolean | null>(null);

  useEffect(() => {
    // Mock authentication check for Phase 7/8
    const checkAuth = () => {
      // For now, we'll simulate being authenticated if we're not on the home page
      const isAuthDir = pathname !== "/";
      setIsAuthenticated(isAuthDir);

      if (!isAuthDir && pathname !== "/") {
        router.push("/");
      }
    };

    checkAuth();
  }, [pathname, router]);

  // Loading state
  if (isAuthenticated === null) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  return <>{children}</>;
}
