#!/usr/bin/env python3
"""
Motionai helper CLI for styles, fonts, setup, and story.js scaffolding

Paste this into any AI coding environment and run commands

Usage:
    python cli.py --help
    python cli.py --setup
    python cli.py --video my-video.mp4
    python cli.py --script "How to grow your email list" --duration 30
    python cli.py --topic "Productivity tips" --duration 60 --aspect 16:9
"""

import json
import sys
import os
import asyncio
from pathlib import Path
from datetime import datetime

# Skill folder path (relative or absolute)
SKILL_ROOT = Path(__file__).parent

class EasyVideoEditor:
    def __init__(self):
        self.styles = self._load_styles()
        self.sfx_map = self._load_sfx_mapping()

    def _load_styles(self):
        """Load all available styles"""
        styles_file = SKILL_ROOT / "styles" / "index.json"
        if styles_file.exists():
            with open(styles_file, 'r') as f:
                return json.load(f)
        return []

    def _load_sfx_mapping(self):
        """Load SFX mapping"""
        mapping_file = SKILL_ROOT / "SFX-MAPPING.md"
        return {
            "slam": ["Clicks"],
            "pop": ["Pop"],
            "tick": ["Clicks"],
            "whoosh": ["Whooshes"],
            "riser": ["Risers"],
            "boom": ["Pop", "Money"],
            "marker": ["Clicks"],
            "strike": ["Clicks"],
            "keys": ["Clicks"],
            "click": ["Clicks"],
            "glitch": ["Ui Sound Effects"],
            "shimmer": ["Whooshes"],
            "sparkle": ["Pop"]
        }

    def quick_start(self):
        return """motionai helper CLI

--style lists styles; --font lists bundled fonts; --sfx lists cue categories.
--setup creates project folders. --topic writes a silent story.js scaffold only.
No live research, transcription, frame rendering, or final MP4 generation is bundled.
"""

    def generate_project_structure(self, output_dir):
        """Generate a clean project folder structure"""
        output = Path(output_dir)
        output.mkdir(exist_ok=True)

        # Create standard folders
        (output / "frames").mkdir(exist_ok=True)
        (output / "audio").mkdir(exist_ok=True)
        (output / "output").mkdir(exist_ok=True)

        # Copy essential files
        files_to_copy = [
            "README.md",
            "STYLES.md",
            "SFX-MAPPING.md",
            "skill.json",
            "references/story-guide.md",
            "references/example-story-warm-canvas.js",
            "server.py",
            "auto-video-editor.py"
        ]

        for f in files_to_copy:
            src = SKILL_ROOT / f
            if src.exists():
                dst = output / f
                if dst.is_dir():
                    continue
                with open(src, 'r') as inf:
                    content = inf.read()
                with open(dst, 'w') as outf:
                    outf.write(content)

        print(f"✅ Created project structure in: {output}")
        return output

    def setup_completion_script(self):
        return """Use the motionai style guides to author a story.js from reviewed script text.
The bundled helper can create a starter scaffold, but does not research, transcribe,
or render frames. Use a configured renderer, then mix local SFX and inspect the output.
"""

    def generate_video_with_topic(self, topic, duration=30, aspect="16:9", style=None, strong_hook=False):
        """Create a silent story.js scaffold from a topic label; no research or render is done."""
        print(f"\n🚀 Creating story scaffold: {topic}")

        # Select style if not provided
        if not style:
            style = self.select_style_by_topic(topic, duration)
        print(f"   Style: {style}")

        # Check for strong hook request
        if strong_hook:
            print("   🔥 Strong Hook: ENABLED - Video will have scroll-stopping opening")

        # Generate story.js with SFX
        story_js = self._build_story_js_with_sfx(topic, duration, style, strong_hook)

        # Write story.js
        story_path = Path.cwd() / "story.js"
        with open(story_path, 'w') as f:
            f.write(story_js)
        print("   Generated: story.js scaffold (silent; no video rendered)")

        return style

    def select_style_by_topic(self, topic, duration):
        """Select best style based on topic and duration"""
        style_map = {
            "business": "creator-motion-graphics",
            "tech": "clean-tech",
            "educational": "chalk-talk",
            "data": "data-story",
            "social": "pop-info"
        }

        topic_lower = topic.lower()
        for keyword, style in style_map.items():
            if keyword in topic_lower:
                return style

        # Fallback based on duration
        if duration > 45:
            return "warm-canvas"
        return "creator-motion-graphics"

    def _build_story_js_with_sfx(self, topic, duration, style, strong_hook=False):
        """Build a silent starter scaffold; no audio is synthesized or rendered."""
        start = 0.1 if strong_hook else 0.5
        end = max(start + 0.1, float(duration) - 0.5)
        topic_literal = json.dumps(topic, ensure_ascii=False)
        return f"""// Starter scaffold only; replace copy and drawing before rendering.
var EDIT = {{
  D: {float(duration):.3f},
  SPANS: [[{start:.3f}, {end:.3f}]],
  draw(ctx, t) {{
    ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
    ctx.fillStyle = '#09090a';
    ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height);
    ctx.fillStyle = '#f4f1ea';
    ctx.font = '60px \"Anton\", sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText({topic_literal}, ctx.canvas.width / 2, ctx.canvas.height / 2);
  }},
  score(k) {{ /* silent: mix selected local SFX with scripts/mix_sfx_ffmpeg.py */ }}
}};
if (typeof module !== 'undefined') module.exports = {{ EDIT }};
"""


def main():
    """Main CLI entry point"""
    if len(sys.argv) == 1:
        # Show help and quick start
        editor = EasyVideoEditor()
        print(editor.quick_start())
        print("\n💡 Tip: Run with --template to get the integration template")
        print("💡 Tip: Run with --setup to create project folders")
        return

    cmd = sys.argv[1]

    if cmd == "--template" or cmd == "-t":
        editor = EasyVideoEditor()
        print(editor.setup_completion_script())

    elif cmd == "--setup" or cmd == "-s":
        output_dir = sys.argv[2] if len(sys.argv) > 2 else "./video-project"
        editor = EasyVideoEditor()
        editor.generate_project_structure(output_dir)

    elif cmd == "--style" or cmd == "-l":
        editor = EasyVideoEditor()
        print("\n🎨 Available Styles:")
        for style in editor.styles:
            print(f"   • {style['title']} - {style['family']}")
        print()

    elif cmd == "--sfx" or cmd == "-sfx":
        editor = EasyVideoEditor()
        print("\n🎵 Sound Effects Categories:")
        for name, files in editor.sfx_map.items():
            print(f"   • {name}: {', '.join(files)}")
        print()

    elif cmd == "--font" or cmd == "-f":
        print("\n🔤 Bundled Font Families:")
        config_path = SKILL_ROOT / "skill.json"
        with open(config_path, "r", encoding="utf-8") as config_file:
            font_config = json.load(config_file)
        for font in font_config.get("fontFamilies", {}):
            print(f"   • {font}")
        print("\nAdditional specimen-image font suggestions (availability varies):")
        print("   See references/font-catalog.md. These names are not bundled font files.")
        print("   Plan 2-3 complementary families across each video, chosen by scene; keep captions consistent and decorative faces sparing.")
        print()

    elif cmd == "--topic" or cmd == "-t":
        # Generate video from topic
        import argparse
        parser = argparse.ArgumentParser()
        parser.add_argument('topic', nargs='?', default='How to be productive')
        parser.add_argument('--duration', type=int, default=30)
        parser.add_argument('--aspect', type=str, default='16:9')
        parser.add_argument('--style', type=str, default=None)
        parser.add_argument('--hook', action='store_true')

        # Parse remaining args
        args = parser.parse_args(sys.argv[2:])

        editor = EasyVideoEditor()
        style = editor.generate_video_with_topic(
            args.topic,
            duration=args.duration,
            aspect=args.aspect,
            style=args.style,
            strong_hook=args.hook
        )

        print("\n✅ story.js scaffold created. No final.mp4 was rendered.")
        print("   Use a configured renderer, then mix local SFX and inspect its output.")

    else:
        print(f"Unknown command: {cmd}")
        print("Use --help for available commands")


if __name__ == "__main__":
    main()
