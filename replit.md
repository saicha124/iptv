# MAC☆ScAn Pro Interface

## Overview

This is a web-based interface for visualizing IPTV MAC scanner operations. The project consists of a React/TypeScript frontend with a cyberpunk/hacker theme and an Express.js backend. Currently, the interface runs in simulation mode - it does not execute actual network scanning operations but simulates the behavior for design and prototyping purposes.

The application is designed to potentially connect to Python-based scanning tools (like the included `Papy_Gogo_Scanner.py`) in the future through a backend API integration.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React 18 with TypeScript
- **Routing**: Wouter (lightweight router)
- **State Management**: TanStack React Query for server state
- **Styling**: Tailwind CSS v4 with custom cyberpunk theme (matrix green, dark backgrounds)
- **UI Components**: shadcn/ui component library built on Radix UI primitives
- **Build Tool**: Vite with custom plugins for Replit integration

### Backend Architecture
- **Framework**: Express.js with TypeScript
- **Server**: HTTP server with Vite middleware in development
- **API Pattern**: RESTful endpoints under `/api/` prefix
- **Storage**: Currently uses in-memory storage (`MemStorage` class) with interface ready for database migration

### Data Layer
- **ORM**: Drizzle ORM configured for PostgreSQL
- **Schema Location**: `shared/schema.ts` contains table definitions for `scan_configs` and `scan_results`
- **Validation**: Zod schemas generated from Drizzle schemas using `drizzle-zod`

### Key Design Decisions

1. **Simulation Mode First**: The frontend simulates scanner behavior using mock data and `setInterval` updates, allowing UI development without backend dependencies.

2. **Shared Schema Pattern**: Database schemas and types are defined in `shared/` directory, accessible to both frontend and backend via path aliases.

3. **Storage Interface Abstraction**: The `IStorage` interface in `server/storage.ts` allows swapping between in-memory and database storage without changing route handlers.

4. **Component Organization**: Scanner-specific components live in `client/src/components/scanner/` while reusable UI components are in `client/src/components/ui/`.

## External Dependencies

### Database
- **PostgreSQL**: Configured via `DATABASE_URL` environment variable
- **Drizzle Kit**: Used for schema migrations (`npm run db:push`)

### Frontend Libraries
- **@tanstack/react-query**: Server state management
- **framer-motion**: Animations for scan results
- **recharts**: Network traffic visualization charts
- **lucide-react**: Icon library

### Backend Libraries
- **express-session**: Session management (with `connect-pg-simple` for PostgreSQL sessions)
- **zod**: Runtime validation

### Python Dependencies (for future integration)
The Python scanner scripts require: `requests`, `colorama`, `urllib3`, `cloudscraper`, `playsound`

### Build & Development
- **tsx**: TypeScript execution for server
- **esbuild**: Server bundling for production
- **Vite**: Frontend development server and build tool