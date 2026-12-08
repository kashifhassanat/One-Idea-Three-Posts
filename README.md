Wrist.Hive gift shop projects

For the gift shop project, choose the [website guide](project-1/README.md) or the [n8n guide](project-1/n8n/README.md). Both start with a gift idea and end with three posts you can review and schedule.

One idea, three posts

Wrist.Hive is my friend's gift shop in Sargodha. One of the shop's posts asks people to build a gift box for a friend. That question became the first idea for this assignment.

How it works

I can type an idea and choose how the post should sound. For the gift box, the tone is warm, like a chat with a friend.

The workflow uses Gemini to turn that idea into three drafts. LinkedIn gets two short paragraphs. X gets a short post. Instagram gets a caption with a few hashtags.

How to try it

1. Open n8n in AutomateJoy and import one-idea-three-posts.json.
2. Open Gemini Chat Model and select your saved Gemini key.
3. Open Idea and Tone. Type your idea and the tone you want.
4. Click Execute workflow. Open Check X Length to see the three posts.

What the tests showed

The three test ideas were a gift box for a friend, a baby girl gift basket, and Nikah plates and booklets. All three runs worked. The X post for the gift box was 101 characters long.

Spaces count toward the X limit. A post with 279 characters passes. At 280, the workflow stops and shows the count.

The screenshots folder shows the gift box run, from the first idea to the three drafts. The full prompt is in AGENTS.md.
