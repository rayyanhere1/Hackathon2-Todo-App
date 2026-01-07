import { betterAuth } from "better-auth";
import { toNextJsHandler } from "better-auth/next-js";

export const auth = betterAuth({
    emailAndPassword: {
        enabled: true
    },
    advanced: {
        // Ensure cookies are accessible across ports/origins for our FastAPI backend
        cookiePrefix: "better-auth",
        useSecureCookies: false, // Development mode
    },
    trustedOrigins: ["http://localhost:3000", "http://127.0.0.1:8000", "http://localhost:8000"]
});

export const { GET, POST } = toNextJsHandler(auth);
