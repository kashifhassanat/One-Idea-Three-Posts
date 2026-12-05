### Wrist.Hive gift posts

Wrist.Hive is a gift shop in Sargodha. The first idea is a gift box for a friend. What would you put in the box first? The workflow uses that question to draft a LinkedIn post, an X post and an Instagram caption.

#### How to run it

1. Start n8n in AutomateJoy. Open One Idea, Three Posts. If you don't see it, open a blank workflow, choose Import from File and pick one-idea-three-posts.json.
2. Open Gemini Chat Model and select your saved key. If you need to add a key, click Create new credential and save your Google AI Studio key there. This workflow uses Gemini Flash (models/gemini-flash-latest).
3. Open Idea and Tone. Type what the post is about and how it should sound. For the gift box, try “warm and curious.”
4. Click Execute workflow. Open Check X Length and choose JSON under Output to read the three posts.

The last step counts the characters in the X post, including spaces. A post with 279 characters passes. At 280, you get an error with the count.

#### Three ideas to try

- Gift box for a friend. Ask what they'd put in first. Keep it warm, like a chat with a friend.
- Gift basket for a baby girl. The family can pick what fits their budget. Keep it kind and practical.
- Nikah plates and booklets. Ask which one the couple wants to pick first. Keep it calm and happy.

#### Prompt used in Write Three Posts

##### Role

Write for Wrist.Hive, a gift shop in Sargodha. Talk to the reader as you would in the shop.

##### Task

Idea: {{ $json.idea }}

Tone: {{ $json.tone }}

Write three posts in plain English. Aim for grade 6 or easier. Use short words and sentences. Use only the facts given. Skip stories about past visits, sales or things the staff said. Skip stock phrases like "the perfect gift." Give each post its own first line.

##### Format

linkedin: Write two short paragraphs. Sound like a shop owner sharing a tip. Keep it professional.

x: Write one post under 280 characters. Count spaces too. Aim for 200 or less. Skip links and emoji.

instagram: Write a short caption. End with two or three hashtags that fit the gift.

Return these three fields as JSON.
