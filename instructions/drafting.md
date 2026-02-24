# Workflow: AI Draft Generation

## Purpose
To automatically generate and attach a draft response to emails classified as "Personal".

## Logic
1. **Check for Existing Drafts**: Before generating a draft, list all drafts in the current `threadId`. If a draft already exists, skip generation to prevent duplicates.
2. **Generate Content**: Use Gemini to write a helpful, friendly, and concise reply based on the original email's context.
3. **Format Draft**:
    - **To**: The original sender.
    - **Subject**: "Re: " + Original Subject.
    - **ThreadId**: The original thread ID.
4. **Create Draft**: Use the Gmail API `users.drafts.create` method.
5. **Constraint**: Never send the email; only create the draft.

## Prompt Guidelines
- Be polite and professional yet friendly.
- Reference specific details from the snippet if appropriate.
- Indicate that this is a generated draft for review.
