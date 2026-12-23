"""AI protocol contracts + deterministic local baseline generators (stdlib only).

Provides protocol specs for common AI tasks and real, valid artifacts for a
subset: text, email, PNG image, WAV sound/music, animated GIF storyboard,
DXF/STL CAD and simple code/plan/summary/classification baselines.

No neural model, GPU, speech engine, image diffusion model or live AI service is
included. Unimplemented contract-only protocols return MODEL_REQUIRED instead
of fabricated output. Baseline artifacts are deterministic utilities, not
learned model output and not production quality.
"""
from __future__ import annotations

import io
import math
import re
import struct
import wave
import zlib
from typing import Any, Callable


class ProtocolError(ValueError):
    pass


def _chunk(tag: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def make_png(width: int = 64, height: int = 48, pattern: str = "gradient") -> bytes:
    if not 8 <= width <= 256 or not 8 <= height <= 256 or width * height > 65536:
        raise ProtocolError("image dimensions out of range (8..256, <=65536 px)")
    if pattern not in ("gradient", "checker", "waves"):
        raise ProtocolError("unknown image pattern")
    rows = bytearray()
    for y in range(height):
        rows.append(0)  # filter type none
        for x in range(width):
            if pattern == "gradient":
                r = x * 255 // (width - 1); g = y * 255 // (height - 1); b = 128
            elif pattern == "checker":
                on = ((x // 8) + (y // 8)) % 2 == 0
                r, g, b = (35, 110, 190) if on else (230, 230, 235)
            else:
                v = int(127 + 100 * math.sin((x + y) / 8.0))
                r, g, b = max(0, min(255, v)), 80, 200 - v // 3
            rows.extend((r, g, b))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) +
            _chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + _chunk(b"IEND", b""))


def _wav_bytes(samples: list[float], rate: int = 8000) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        frames = bytearray()
        for s in samples:
            v = int(max(-1.0, min(1.0, s)) * 32767)
            frames.extend(struct.pack("<h", v))
        w.writeframes(bytes(frames))
    return buf.getvalue()


def make_sound(duration_s: float = 0.25, frequency: float = 440.0, rate: int = 8000) -> bytes:
    if not 0.02 <= duration_s <= 2.0 or not 20.0 <= frequency <= 4000.0 or not 4000 <= rate <= 16000:
        raise ProtocolError("invalid sound parameters")
    n = max(1, int(duration_s * rate))
    samples = []
    for i in range(n):
        t = i / rate
        env = min(1.0, i / max(1, rate // 100)) * min(1.0, (n - i) / max(1, rate // 100))
        samples.append(0.3 * env * math.sin(2 * math.pi * frequency * t))
    return _wav_bytes(samples, rate)


def make_music(root_hz: float = 261.63, notes: tuple[int, ...] | None = None, note_s: float = 0.12, rate: int = 8000) -> bytes:
    notes = notes or (0, 2, 4, 7, 4, 2, 0, 7, 9, 7, 4, 2)
    if not 1 <= len(notes) <= 24 or not 0.03 <= note_s <= 1.0 or not 55.0 <= root_hz <= 1000.0 or not 4000 <= rate <= 16000:
        raise ProtocolError("invalid music parameters")
    samples: list[float] = []
    for semitone in notes:
        freq = root_hz * (2.0 ** (int(semitone) / 12.0))
        n = max(1, int(note_s * rate))
        for i in range(n):
            t = i / rate
            env = math.exp(-3.0 * i / n)
            samples.append(0.25 * env * (math.sin(2 * math.pi * freq * t) + 0.25 * math.sin(4 * math.pi * freq * t)))
    return _wav_bytes(samples, rate)


def _gif_lzw(indices: list[int], min_code_size: int = 3) -> bytes:
    clear = 1 << min_code_size
    end = clear + 1
    code_size = min_code_size + 1
    codes: list[int] = []
    for idx in indices:
        codes.extend((clear, idx))
    codes.append(end)
    out = bytearray(); buf = 0; nbits = 0
    for code in codes:
        buf |= code << nbits; nbits += code_size
        while nbits >= 8:
            out.append(buf & 0xFF); buf >>= 8; nbits -= 8
    if nbits:
        out.append(buf & 0xFF)
    return bytes(out)


def make_gif(width: int = 32, height: int = 24, frames: int = 3, delay_cs: int = 10) -> bytes:
    if not 2 <= width <= 128 or not 2 <= height <= 128 or not 1 <= frames <= 12 or not 1 <= delay_cs <= 100:
        raise ProtocolError("invalid GIF parameters")
    palette = bytes([
        15, 23, 42,   30, 64, 175,   6, 182, 212,   16, 185, 129,
        234, 179, 8,  249, 115, 22, 239, 68, 68,  226, 232, 240,
    ])
    data = bytearray(b"GIF89a")
    data += struct.pack("<HHBBB", width, height, 0xF2, 0, 0)
    data += palette
    data += b"\x21\xFF\x0BNETSCAPE2.0\x03\x01\x00\x00\x00"
    for f in range(frames):
        data += b"\x21\xF9\x04\x04" + struct.pack("<H", delay_cs) + b"\x00\x00"
        data += b"\x2C" + struct.pack("<HHHHB", 0, 0, width, height, 0)
        data.append(3)
        indices = [((x // 4) + (y // 4) + f) % 8 for y in range(height) for x in range(width)]
        lzw = _gif_lzw(indices, 3)
        for i in range(0, len(lzw), 255):
            block = lzw[i:i + 255]
            data.append(len(block)); data.extend(block)
        data.append(0)
    data.append(0x3B)
    return bytes(data)


def make_dxf(shape: str = "rect", width: float = 100.0, height: float = 60.0, radius: float = 25.0) -> str:
    if shape not in ("rect", "box", "circle") or width <= 0 or height <= 0 or radius <= 0:
        raise ProtocolError("invalid CAD parameters")
    lines = ["0", "SECTION", "2", "ENTITIES"]
    if shape == "circle":
        lines += ["0", "CIRCLE", "8", "0", "10", "0", "20", "0", "40", f"{radius:g}"]
    else:
        p = ((0.0, 0.0), (width, 0.0), (width, height), (0.0, height))
        for i in range(4):
            x1, y1 = p[i]; x2, y2 = p[(i + 1) % 4]
            lines += ["0", "LINE", "8", "0", "10", f"{x1:g}", "20", f"{y1:g}", "11", f"{x2:g}", "21", f"{y2:g}"]
    lines += ["0", "ENDSEC", "0", "EOF"]
    return "\n".join(lines) + "\n"


def _normal(a: tuple[float, float, float], b: tuple[float, float, float], c: tuple[float, float, float]) -> tuple[float, float, float]:
    u = (b[0] - a[0], b[1] - a[1], b[2] - a[2]); v = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    mag = math.sqrt(sum(x * x for x in n)) or 1.0
    return (n[0] / mag, n[1] / mag, n[2] / mag)


def make_stl(width: float = 10.0, height: float = 10.0, depth: float = 10.0) -> str:
    if not all(0 < v <= 10000 for v in (width, height, depth)):
        raise ProtocolError("invalid STL dimensions")
    w, h, d = float(width), float(height), float(depth)
    v = [(0, 0, 0), (w, 0, 0), (w, h, 0), (0, h, 0), (0, 0, d), (w, 0, d), (w, h, d), (0, h, d)]
    faces = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
             (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]
    lines = ["solid aetherius_cad"]
    for ia, ib, ic in faces:
        a, b, c = v[ia], v[ib], v[ic]
        n = _normal(a, b, c)
        lines.append(f"  facet normal {n[0]:.6g} {n[1]:.6g} {n[2]:.6g}")
        lines.append("    outer loop")
        for p in (a, b, c):
            lines.append(f"      vertex {p[0]:.6g} {p[1]:.6g} {p[2]:.6g}")
        lines += ["    endloop", "  endfacet"]
    lines.append("endsolid aetherius_cad")
    return "\n".join(lines) + "\n"


def make_text(prompt: str, max_words: int = 40, style: str = "neutral") -> str:
    words = prompt.split()
    if not words or not 5 <= max_words <= 200:
        raise ProtocolError("prompt and max_words 5..200 required")
    topic = " ".join(words[:12])
    text = (f"[{style}] Draft response for: {topic}. "
            "This deterministic local baseline structures the request into an objective, key considerations and next steps. "
            "It is not a trained language-model output and should be reviewed before use.")
    return " ".join(text.split()[:max_words])


def make_email(to: str, subject: str, intent: str, tone: str = "professional") -> dict[str, str]:
    if not to.strip() or not subject.strip() or not intent.strip():
        raise ProtocolError("to, subject and intent required")
    intro = "I hope this message finds you well." if tone == "formal" else "Quick note:"
    body = (f"Hello,\n\n{intro}\n\n{intent.strip()}\n\nPlease let me know if you need anything further.\n\n"
            "Best regards,\nAetherius local baseline")
    return {"to": to.strip(), "subject": subject.strip(), "body": body}


def make_code(spec: str, language: str = "python", function_name: str = "solution") -> str:
    if not spec.strip() or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", function_name):
        raise ProtocolError("spec and valid function_name required")
    safe_spec = " ".join(spec.split())[:200]
    if language == "python":
        return f'def {function_name}():\n    """TODO: {safe_spec}"""\n    raise NotImplementedError("implement via reviewed code/model")\n'
    if language in ("javascript", "typescript"):
        return f'// TODO: {safe_spec}\nexport function {function_name}() {{\n  throw new Error("implement via reviewed code/model");\n}}\n'
    raise ProtocolError("unsupported baseline language")


def make_plan(goal: str, steps: int = 5) -> list[str]:
    if not goal.strip() or not 2 <= steps <= 12:
        raise ProtocolError("goal and steps 2..12 required")
    templates = [
        f"Clarify success criteria for: {goal}",
        "Identify constraints, risks and required permissions",
        "Gather evidence and inputs",
        "Implement in small verifiable increments",
        "Test, review and record evidence",
        "Deploy with owner approval and rollback plan",
        "Monitor, audit and improve",
    ]
    out = templates[:steps]
    for i in range(len(out), steps):
        out.append(f"Follow-up task {i + 1} for: {goal}")
    return out


def summarize_text(text: str, max_sentences: int = 2) -> str:
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    if not sentences or not 1 <= max_sentences <= 10:
        raise ProtocolError("text and max_sentences 1..10 required")
    return " ".join(sentences[:max_sentences])


def classify_text(text: str, labels: list[str]) -> dict[str, Any]:
    if not text.strip() or len(labels) < 2 or any(not l.strip() for l in labels):
        raise ProtocolError("text and at least two labels required")
    words = set(re.findall(r"[a-z0-9]+", text.lower()))
    scored = []
    for i, label in enumerate(labels):
        parts = set(re.findall(r"[a-z0-9]+", label.lower()))
        scored.append((len(words & parts), -i, label))
    score, _, label = max(scored)
    return {"label": label, "matches": score, "method": "deterministic_keyword_overlap"}


IMPLEMENTED_PROTOCOLS: tuple[str, ...] = (
    "generate_text", "generate_email", "generate_image", "generate_sound", "generate_music",
    "generate_video", "ai_assisted_cad", "generate_code", "generate_plan", "summarize", "classify",
)


def _spec(pid: str, name: str, modality: str, direction: str, status: str, description: str) -> dict[str, str]:
    return {"id": pid, "name": name, "modality": modality, "direction": direction, "status": status, "description": description}


PROTOCOL_SPECS: tuple[dict[str, str], ...] = (
    _spec("generate_text", "Generate Text", "text", "out", "local_baseline", "Generate a draft text response."),
    _spec("generate_email", "Generate Email", "text", "out", "local_baseline", "Generate structured email subject/body."),
    _spec("generate_image", "Generate Image", "image", "out", "local_baseline", "Generate a valid PNG image."),
    _spec("generate_sound", "Generate Sound", "audio", "out", "local_baseline", "Generate a valid WAV tone/audio clip."),
    _spec("generate_music", "Generate Music", "audio", "out", "local_baseline", "Generate a valid WAV melodic clip."),
    _spec("generate_video", "Generate Video", "video", "out", "local_baseline", "Generate a valid animated GIF storyboard."),
    _spec("ai_assisted_cad", "AI-Assisted CAD", "cad", "out", "local_baseline", "Generate DXF geometry or STL box mesh."),
    _spec("generate_code", "Generate Code", "code", "out", "local_baseline", "Generate a reviewed-implementation stub."),
    _spec("generate_plan", "Generate Plan", "text", "out", "local_baseline", "Generate a bounded step plan."),
    _spec("summarize", "Summarize", "text", "inout", "local_baseline", "Extractive first-sentence summary."),
    _spec("classify", "Classify", "text", "inout", "local_baseline", "Keyword-overlap baseline classifier."),
    _spec("translate", "Translate", "text", "inout", "contract_only", "Needs a trained translation model."),
    _spec("chat", "Conversational Chat", "text", "inout", "contract_only", "Needs a live/on-device language model."),
    _spec("reason", "Reason / Plan with Tools", "text", "inout", "contract_only", "Needs model + tool permission hooks."),
    _spec("extract_entities", "Extract Entities", "text", "inout", "contract_only", "Needs an NER model or reviewed rules."),
    _spec("embed", "Generate Embedding", "vector", "out", "contract_only", "Needs an embedding model; local feature-hash prototype exists separately."),
    _spec("speech_to_text", "Speech-to-Text", "audio", "in", "contract_only", "Needs an ASR model and microphone integration."),
    _spec("text_to_speech", "Text-to-Speech", "audio", "out", "contract_only", "Needs a TTS voice model; generate_sound is only a tone baseline."),
    _spec("image_to_text", "Image Understanding", "vision", "in", "contract_only", "Needs a trained vision-language model."),
    _spec("image_to_image", "Image-to-Image", "vision", "inout", "contract_only", "Needs a trained image editing model."),
    _spec("video_to_text", "Video Understanding", "video", "in", "contract_only", "Needs a trained video-language model."),
    _spec("music_to_audio", "Music Arrangement", "audio", "inout", "contract_only", "Needs a trained music model; generate_music is a tone baseline."),
    _spec("cad_to_text", "CAD Understanding", "cad", "in", "contract_only", "Needs geometry parsing + trained model; baseline emits DXF/STL."),
    _spec("tool_call", "Tool-Calling Protocol", "agentic", "inout", "contract_only", "Needs permissioned agent runtime and approval gate."),
    _spec("multimodal_generate", "Multimodal Generation", "multimodal", "inout", "contract_only", "Needs trained multimodal foundation model."),
)


class AIProtocolEngine:
    SIMULATION_ONLY = True
    live_model = False

    def __init__(self):
        self.specs = {p["id"]: dict(p) for p in PROTOCOL_SPECS}
        self.handlers: dict[str, Callable[[dict[str, Any]], dict[str, Any]]] = {
            "generate_text": self._generate_text, "generate_email": self._generate_email,
            "generate_image": self._generate_image, "generate_sound": self._generate_sound,
            "generate_music": self._generate_music, "generate_video": self._generate_video,
            "ai_assisted_cad": self._ai_assisted_cad, "generate_code": self._generate_code,
            "generate_plan": self._generate_plan, "summarize": self._summarize, "classify": self._classify,
        }

    def list_protocols(self) -> list[dict[str, str]]:
        return [dict(v) for _, v in sorted(self.specs.items())]

    def coverage(self) -> dict[str, Any]:
        counts: dict[str, int] = {}
        for p in self.specs.values():
            counts[p["status"]] = counts.get(p["status"], 0) + 1
        return {"protocols": len(self.specs), "by_status": dict(sorted(counts.items())),
                "implemented": sorted(self.handlers), "live_model": False}

    def execute(self, protocol: str, request: dict[str, Any] | None = None) -> dict[str, Any]:
        if protocol not in self.specs:
            raise ProtocolError("unknown protocol: " + protocol)
        req = dict(request or {})
        spec = self.specs[protocol]
        handler = self.handlers.get(protocol)
        if handler is None:
            return {"protocol": protocol, "status": "MODEL_REQUIRED", "implemented": False,
                    "live_model": False, "note": spec["description"]}
        try:
            result = handler(req)
        except ProtocolError:
            raise
        except (KeyError, TypeError, ValueError) as exc:
            raise ProtocolError(f"invalid request for {protocol}: {exc}") from None
        return {"protocol": protocol, "status": "ok", "engine": "deterministic_local_baseline",
                "live_model": False, **result}

    def _generate_text(self, r: dict[str, Any]) -> dict[str, Any]:
        return {"mime": "text/plain", "text": make_text(str(r["prompt"]), int(r.get("max_words", 40)), str(r.get("style", "neutral")))}

    def _generate_email(self, r: dict[str, Any]) -> dict[str, Any]:
        return make_email(str(r["to"]), str(r["subject"]), str(r["intent"]), str(r.get("tone", "professional")))

    def _generate_image(self, r: dict[str, Any]) -> dict[str, Any]:
        data = make_png(int(r.get("width", 64)), int(r.get("height", 48)), str(r.get("pattern", "gradient")))
        return {"mime": "image/png", "data": data, "bytes": len(data)}

    def _generate_sound(self, r: dict[str, Any]) -> dict[str, Any]:
        data = make_sound(float(r.get("duration_s", 0.25)), float(r.get("frequency", 440.0)), int(r.get("rate", 8000)))
        return {"mime": "audio/wav", "data": data, "bytes": len(data)}

    def _generate_music(self, r: dict[str, Any]) -> dict[str, Any]:
        notes = tuple(r.get("notes", (0, 2, 4, 7, 4, 2, 0, 7, 9, 7, 4, 2)))
        data = make_music(float(r.get("root_hz", 261.63)), notes, float(r.get("note_s", 0.12)), int(r.get("rate", 8000)))
        return {"mime": "audio/wav", "data": data, "bytes": len(data)}

    def _generate_video(self, r: dict[str, Any]) -> dict[str, Any]:
        data = make_gif(int(r.get("width", 32)), int(r.get("height", 24)), int(r.get("frames", 3)), int(r.get("delay_cs", 10)))
        return {"mime": "image/gif", "data": data, "frames": int(r.get("frames", 3)), "bytes": len(data)}

    def _ai_assisted_cad(self, r: dict[str, Any]) -> dict[str, Any]:
        fmt = str(r.get("format", "dxf"))
        if fmt == "stl":
            text = make_stl(float(r.get("width", 10)), float(r.get("height", 10)), float(r.get("depth", 10)))
            return {"mime": "model/stl", "format": "stl", "text": text}
        if fmt == "dxf":
            shape = str(r.get("shape", "rect"))
            text = make_dxf(shape, float(r.get("width", 100)), float(r.get("height", 60)), float(r.get("radius", 25)))
            return {"mime": "image/vnd.dxf", "format": "dxf", "text": text}
        raise ProtocolError("unsupported CAD format")

    def _generate_code(self, r: dict[str, Any]) -> dict[str, Any]:
        return {"language": str(r.get("language", "python")), "text": make_code(str(r["spec"]), str(r.get("language", "python")), str(r.get("function_name", "solution")))}

    def _generate_plan(self, r: dict[str, Any]) -> dict[str, Any]:
        return {"steps": make_plan(str(r["goal"]), int(r.get("steps", 5)))}

    def _summarize(self, r: dict[str, Any]) -> dict[str, Any]:
        return {"text": summarize_text(str(r["text"]), int(r.get("max_sentences", 2)))}

    def _classify(self, r: dict[str, Any]) -> dict[str, Any]:
        return classify_text(str(r["text"]), list(r["labels"]))


__all__ = ["ProtocolError", "make_png", "make_sound", "make_music", "make_gif", "make_dxf", "make_stl", "make_text",
           "make_email", "make_code", "make_plan", "summarize_text", "classify_text", "IMPLEMENTED_PROTOCOLS",
           "PROTOCOL_SPECS", "AIProtocolEngine"]
