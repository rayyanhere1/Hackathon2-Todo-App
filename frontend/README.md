# Todo App Frontend

Next.js frontend for the Todo Application, built with Tailwind CSS, Better Auth, and React Query.

## Prerequisites

- Node.js 18+
- npm (included with Node.js)

## Environment Setup

Create a `.env.local` file in this directory with the following variables:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
BETTER_AUTH_SECRET=your_better_auth_secret_here
```

## Installation

```bash
npm install
```

## Running the Application

```bash
npm run dev
```

The application will be available at [http://localhost:3000](http://localhost:3000).

## Tech Stack

- **Framework**: [Next.js](https://nextjs.org/) (App Router)
- **Styling**: [Tailwind CSS](https://tailwindcss.com/)
- **Authentication**: [Better Auth](https://better-auth.com/)
- **Data Fetching**: [React Query](https://tanstack.com/query/latest) (for polling)
- **Language**: TypeScript

## Key Components

- **Navbar**: Main navigation and user profile.
- **TaskForm**: Inline form for quick task creation.
- **TaskCard**: Display and management of individual tasks.
- **ErrorBoundary**: Graceful handling of React execution errors.

## Project Structure

- `src/app`: Application pages and routing.
- `src/components`: Reusable UI components.
- `src/lib`: Utility functions and API clients.
- `src/components/ErrorBoundary.tsx`: Global error handling component.
