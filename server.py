#!/usr/bin/env python3
"""
Local style-demo preview server
Serves the bundled style player for localhost preview; it does not render final video
Usage: python server.py [PORT] [STYLE] [TOPIC]
"""

import http.server
import socketserver
import os
import json
import sys
import subprocess
import urllib.parse
from pathlib import Path
from datetime import datetime

# Get the skill folder location
SKILL_DIR = Path(__file__).parent

class VideoServerHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler for video server with SFX support"""

    def __init__(self, *args, title="My Video", style="creator-motion-graphics",
                 topic="Generated Video", **kwargs):
        self.video_title = title
        self.video_style = style
        self.video_topic = topic
        super().__init__(*args, directory=str(SKILL_DIR), **kwargs)

    def do_GET(self):
        """Handle GET requests"""
        if self.path == "/":
            self.serve_player()
        elif self.path == "/api/info":
            self.serve_video_info()
        else:
            super().do_GET()

    def serve_player(self):
        """Serve the video player page with SFX enabled"""
        player_html = SKILL_DIR / "server" / "player.html"

        # Load style config
        style_path = SKILL_DIR / "styles" / self.video_style / "style.json"
        if style_path.exists():
            with open(style_path, 'r') as f:
                style_config = json.load(f)
        else:
            style_config = {"title": self.video_style}

        # Render the player HTML
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>{self.video_title} - AI Video Editor</title>
    <link rel="stylesheet" href="/server/style.css">
    <style>
        :root {{
            color-scheme: dark;
            --bg: #0b0b0d;
            --panel: #141417;
            --ink: #f2f0ea;
            --dim: #8d8c93;
            --line: #26262c;
            --acc: #7aa7ff;
            --video-bg: #000000;
        }}
        html, body {{ margin: 0; background: var(--bg); color: var(--ink); font: 14px "Inter", system-ui, sans-serif; }}
        .wrap {{ max-width: 1180px; margin: 0 auto; padding: 20px 16px 28px; display: grid; gap: 12px; }}
        h1 {{ font-size: 20px; margin: 0; font-weight: 700; }}
        .meta {{ color: var(--dim); margin: 0; }}
        .stage {{ position: relative; width: 100%; aspect-ratio: 16 / 9; background: var(--video-bg); border-radius: 10px; overflow: hidden; border: 1px solid var(--line); }}
        .stage canvas {{ position: absolute; inset: 0; width: 100%; height: 100%; display: block; }}
        .stage video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
        .controls {{ display: flex; flex-wrap: wrap; align-items: center; gap: 10px 12px; background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; }}
        .controls button {{ font: 600 14px inherit; font-family: inherit; color: var(--ink); background: transparent; border: 1px solid var(--line); border-radius: 7px; padding: 8px 12px; cursor: pointer; }}
        #play {{ min-width: 82px; background: var(--ink); color: #0b0b0d; border-color: var(--ink); }}
        .track {{ position: relative; flex: 1 1 260px; min-width: 0; }}
        #scrub {{ width: 100%; accent-color: var(--acc); }}
        #marks {{ position: absolute; left: 0; right: 0; top: -6px; height: 4px; pointer-events: none; }}
        #marks i {{ position: absolute; top: 0; height: 4px; border-radius: 2px; background: var(--acc); opacity: 0.8; }}
        #time {{ font-variant-numeric: tabular-nums; color: var(--dim); min-width: 110px; text-align: right; }}
        #sound {{ min-width: 100px; }}
        .topic-info {{ background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 12px; margin-bottom: 12px; }}
        .topic-info h3 {{ margin: 0 0 8px 0; color: var(--acc); }}
        .topic-info p {{ margin: 0; color: var(--ink); }}
        .audio-status {{ font-size: 12px; color: var(--dim); margin-top: 4px; }}
    </style>
</head>
<body>
    <div class="wrap">
        <h1>{self.video_title}</h1>
        <p class="meta">Preview with audio. Blue marks = graphics sections. Space = play/pause.</p>

        <div class="topic-info">
            <h3>🎯 Topic: {self.video_topic}</h3>
            <p>Style: {style_config.get('title', self.video_style)} | Duration: {self.duration}s | Aspect: 16:9</p>
            <div class="audio-status" id="audio-status">🔊 Audio enabled</div>
        </div>

        <div class="stage">
            <canvas id="stage" width="1280" height="720"></canvas>
            <video id="video-player" preload="metadata" crossorigin="anonymous" style="display: none;"></video>
        </div>

        <div class="controls">
            <button id="play" type="button">Play</button>
            <div class="track">
                <div id="marks"></div>
                <input id="scrub" type="range" min="0" max="1" step="0.01" value="0" aria-label="Timeline">
            </div>
            <span id="time">0:00.0</span>
            <button id="sound" type="button" aria-pressed="true">Effects on</button>
            <button id="fullscreen" type="button">Fullscreen</button>
        </div>
    </div>

    <script src="{self.video_style}/base.js"></script>
    <script src="/server/video-player.js"></script>
</body>
</html>"""

        # Write the HTML to response
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html.encode('utf-8'))

    def serve_video_info(self):
        """Serve video metadata as JSON"""
        info = {
            "title": self.video_title,
            "style": self.video_style,
            "topic": self.video_topic,
            "duration": getattr(self, 'duration', 20),
            "aspect_ratio": "16:9",
            "sfx_enabled": True,
            "styles": [s['title'] for s in SKILL_DIR.glob("styles/*/style.json")],
            "sfx_categories": ["Clicks", "Whooshes", "Pop", "Risers", "Music", "Ambient"]
        }

        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(info, indent=2).encode('utf-8'))


class VideoServer:
    """Local preview server; project generation and rendering are not bundled."""

    def __init__(self, port=8080, style="creator-motion-graphics"):
        self.port = port
        self.style = style
        self.topic = "Generated Video"
        self.duration = 20
        self.website_root = None

    def generate_script(self, topic, duration, style):
        """Live research/script generation is not implemented by this server."""
        raise NotImplementedError("Supply reviewed script text; this server does not research topics.")

    def confirm_video_settings(self, topic, style, duration, aspect_ratio="16:9"):
        """Confirm video settings with user"""
        print("\n" + "="*60)
        print("🎬 VIDEO SETTINGS CONFIRMATION")
        print("="*60)
        print(f"\nTopic: {topic}")
        print(f"Style: {style}")
        print(f"Duration: {duration} seconds")
        print(f"Aspect Ratio: {aspect_ratio}")

        # Check duration bounds
        if duration < 5:
            print("\n⚠️  Warning: Short duration may not be effective")
        elif duration > 120:
            print("\n⚠️  Warning: Very long duration may lose engagement")

        return True

    def start_local_server(self, output_dir, port=8080):
        """Start the local video server"""
        print(f"\n🌐 Starting local video server at: http://localhost:{port}")
        print(f"📦 Serving from: {output_dir}")
        print(f"\nPress Ctrl+C to stop the server\n")

        os.chdir(output_dir)

        with socketserver.TCPServer(("", port), VideoServerHandler) as httpd:
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("\n\n🛑 Server stopped")


def main():
    """Main entry point for the video server"""
    import argparse

    parser = argparse.ArgumentParser(description='AI Video Editor Local Server')
    parser.add_argument('--port', type=int, default=8080, help='Server port')
    parser.add_argument('--style', default='creator-motion-graphics', help='Video style')
    parser.add_argument('--topic', default='', help='Video topic')
    parser.add_argument('--duration', type=int, default=20, help='Video duration in seconds')
    parser.add_argument('--aspect', default='16:9', help='Video aspect ratio')
    parser.add_argument('--output', type=str, help='Output directory')
    parser.add_argument('--generate', action='store_true', help='Unavailable: this server does not generate or render videos')

    args = parser.parse_args()

    server = VideoServer(port=args.port, style=args.style)

    if args.generate:
        print("--generate is unavailable: this server only serves an existing project for preview.")
        print("It does not research topics or render a final MP4.")
        return

    else:
        # Just serve
        if args.output:
            os.chdir(args.output)

        server.start_local_server(Path.cwd(), args.port)


if __name__ == "__main__":
    main()