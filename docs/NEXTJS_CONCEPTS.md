# Next.js & React Concepts Guide

## 1. React Components
A **Component** is a reusable UI building block (a TypeScript function returning JSX/HTML).
We split the UI into focused components:
- `HomePage` (`src/app/page.tsx`): Owns the main task list state and talks to `api.ts`.
- `TaskForm` (`src/components/TaskForm.tsx`): Handles creating and editing a task.
- `TaskList` (`src/components/TaskList.tsx`): Renders the list or empty state.
- `TaskItem` (`src/components/TaskItem.tsx`): Renders one task card with priority badge, deadline, checkbox, Edit, and Delete buttons.

## 2. Props vs. State
- **State (`useState`)**: Data owned and changed *inside* a component (e.g., `tasks`, `isLoading`, `error`, `filter`). When state updates, React re-renders the UI.
- **Props**: Data and callback functions passed *down* from a parent component to a child component (e.g., `<TaskItem task={task} onDelete={handleDelete} />`).

## 3. `useEffect`
`useEffect(() => { loadTasks(); }, []);` runs **once** when the page first mounts in the browser, fetching tasks from Flask.

## 4. `fetch` & Communicating with Flask
In `src/lib/api.ts`, we use the browser's `fetch()` API to send HTTP requests to `http://localhost:5000/api/tasks`.
- Flask-CORS allows `http://localhost:3000` to read the JSON responses.
- `handleResponse()` checks `if (!response.ok)` and throws a readable `Error` using Flask's JSON `message` field.

## 5. Loading States & Error Handling
- `isLoading` shows `"Loading tasks..."` while the initial `GET /api/tasks` is in flight.
- `isSubmitting` disables the form button (`"Saving..."`) to prevent duplicate submissions.
- `error` displays a red banner whenever a network or validation error occurs.
