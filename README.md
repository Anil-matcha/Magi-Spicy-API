# Magi Spicy API: Magi 2 Spicy video

Python, curl and JavaScript examples for the [Magi 2 Spicy API](https://muapi.ai/magi-spicy) on [Muapi](https://muapi.ai): relaxed-moderation text, image and reference to video with generated audio, 4 to 30 seconds, 540p to 1080p.

**Magi 2.5 Spicy is not available yet.** There is no endpoint, price or date. You can join the waitlist on the [Magi Spicy page](https://muapi.ai/magi-spicy).

[Get an API key](https://muapi.ai/access-keys) · [API reference](https://muapi.ai/docs/api-reference)

<!-- packages:start -->
## 📦 Install

| Model | Use | Install |
| --- | --- | --- |
| Magi 2 Spicy | JavaScript / TypeScript | [`npm install magi-2-spicy-api`](https://www.npmjs.com/package/magi-2-spicy-api) |
| Magi 2 Spicy | n8n | community node [`n8n-nodes-magi-2-spicy-api`](https://www.npmjs.com/package/n8n-nodes-magi-2-spicy-api) |

These call MuAPI's hosted API, which needs a [key](https://muapi.ai/access-keys); every run is billed.
<!-- packages:end -->

## Related Projects

- [Magi Spicy API on Hugging Face](https://huggingface.co/Muapi/Magi-Spicy-API)
- [Magi-2-API](https://github.com/Anil-matcha/Magi-2-API): standard Magi 2 and Magi 2.5 video API examples
- [Magi-2.5-API](https://github.com/Anil-matcha/Magi-2.5-API): Python guide for Magi 2.5
- [Vidu-Spicy-API](https://github.com/Anil-matcha/Vidu-Spicy-API): Vidu Spicy video examples
- [AI-Video-API](https://github.com/Anil-matcha/AI-Video-API): video generation models compared through one API
- [muapi-cli](https://github.com/SamurAIGPT/muapi-cli): call Muapi models from the terminal

## Endpoints

| Workflow | Endpoint | Input |
|---|---|---|
| Text to video | [`magi-2-spicy-text-to-video`](https://muapi.ai/playground/magi-2-spicy-text-to-video) | prompt |
| Image to video | [`magi-2-spicy-image-to-video`](https://muapi.ai/playground/magi-2-spicy-image-to-video) | first frame, prompt, optional last frame |
| Reference to video | [`magi-2-spicy-reference-to-video`](https://muapi.ai/playground/magi-2-spicy-reference-to-video) | prompt and reference images, videos or audio |

## Price per second of output

| Resolution | Spicy | 5 s clip |
|---|---|---|
| 540p | $0.0375 | $0.1875 |
| 720p | $0.075 | $0.375 |
| 1080p | $0.10 | $0.50 |

## Quickstart

```bash
git clone https://github.com/Anil-matcha/Magi-Spicy-API.git
cd Magi-Spicy-API
pip install -r requirements.txt
export MUAPI_API_KEY=your_api_key_here
python examples/text_to_video.py
```

### curl

```bash
curl -X POST https://api.muapi.ai/api/v1/magi-2-spicy-text-to-video \
  -H "Content-Type: application/json" \
  -H "x-api-key: $MUAPI_API_KEY" \
  -d '{"prompt": "A dancer on a neon-lit rooftop at night.", "resolution": "720p", "duration": 5}'

curl https://api.muapi.ai/api/v1/predictions/REQUEST_ID/result -H "x-api-key: $MUAPI_API_KEY"
```

### JavaScript

```js
const headers = { "x-api-key": process.env.MUAPI_API_KEY, "Content-Type": "application/json" };
const res = await fetch("https://api.muapi.ai/api/v1/magi-2-spicy-text-to-video", {
  method: "POST",
  headers,
  body: JSON.stringify({ prompt: "A dancer on a neon-lit rooftop at night.", resolution: "720p", duration: 5 }),
});
const { request_id } = await res.json();
console.log(request_id);
```

## Request fields

| Field | Used by | Notes |
|---|---|---|
| `prompt` | all | Required, up to 8000 characters |
| `image_url` | image to video | First frame |
| `last_image` | image to video | Last frame, 1080p only |
| `images_list` | reference to video | Up to 10 images |
| `videos_list` | reference to video | Up to 5 clips, 30 s combined |
| `audios_list` | reference to video | Up to 5 clips, 30 s combined |
| `resolution` | all | 540p, 720p or 1080p (default) |
| `duration` | all | 4 to 30 seconds (default 5) |
| `aspect_ratio` | all | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 |
| `generate_audio` | all | Default true |
| `seed` | all | Optional |
| `webhook_url` | all | Optional callback |

Submitting returns `{"request_id": "...", "status": "processing"}`. A completed result has `status` `completed` and the video URL in `outputs`.

## Content rules

Moderation is relaxed, not removed. Sexual content involving minors is never allowed, and neither is sexual content depicting a real person without their consent. The [Muapi terms](https://muapi.ai/terms) apply to every request, and the upstream service can restrict some accounts and regions.
