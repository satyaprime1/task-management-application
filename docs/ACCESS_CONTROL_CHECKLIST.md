# Task access-control regression checklist

The task manager supports authenticated users and user-specific task access. Use this checklist when changing task routes or API handlers.

## Authentication

- Registration stores a password hash, never a plaintext password.
- Login establishes the expected authenticated session.
- Logout ends the session.
- Protected task pages and write endpoints reject anonymous requests.

## Task ownership

- A user can view their own tasks.
- A user can create a task associated with their account.
- A user can update or delete their own task.
- A user cannot read, update, or delete another user's task by changing an ID in the URL or request body.

## Task state and filters

- Completion changes are persisted.
- Priority and due-date values remain consistent after editing.
- Search and status/priority filters do not expose tasks belonging to another account.
- Dashboard statistics are calculated for the signed-in user.

## API parity

Apply the same authentication and ownership rules to JSON API routes as to browser routes. Test both successful owner requests and denied cross-user requests.
