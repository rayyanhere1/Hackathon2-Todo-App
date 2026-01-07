# Todo App (Evolution Phase II)

A production-grade Full-Stack Todo Application with secure user isolation, real-time updates, and serverless PostgreSQL integration.

## Project Structure

This repository contains two main components:

- `/backend`: A FastAPI service powered by [Neon PostgreSQL](https://neon.tech/) and [SQLModel](https://sqlmodel.tiangolo.com/).
- `/frontend`: A Next.js 15 dashboard built with [Better Auth](https://better-auth.com/) and [Tailwind CSS](https://tailwindcss.com/).

## Core Features

- **Secure Authentication**: End-to-end user identification using JWT via Better Auth.
- **User Isolation**: Strict database-level isolation ensuring users only access their personal task lists.
- **Real-Time Updates**: Automatic task list synchronization across multiple browser tabs via polling.
- **Responsive UI**: Mobile-first design with high accessibility (ARIA compliant).
- **Graceful Error Handling**: Global React Error Boundaries and tailored API failure states.

## Getting Started

Refer to the component-level documentation for setup instructions:

1. [Backend Setup & API Documentation](./backend/README.md)
2. [Frontend Setup & UI Guide](./frontend/README.md)
3. [Full-Stack Implementation tasks](./specs/001-fullstack-todo-web/tasks.md)

## Tech Stack

- **Backend**: Python 3.13, FastAPI, SQLModel, Psycopg 3, Neon PostgreSQL.
- **Frontend**: TypeScript, Next.js 15, Tailwind CSS, Better Auth, TanStack Query.

## Deployment

The application is built for cloud-native deployment.
- **Database**: Serverless Aurora-compatible PostgreSQL via Neon.
- **Backend**: Docker-ready FastAPI container.
- **Frontend**: Optimized static and dynamic routes for Vercel/Netlify.

## License

MIT
