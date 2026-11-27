#!/usr/bin/env python3
"""Generate professional avatar SVGs for testimonials"""
import os

OUT_DIR = "/home/lena/selara-website/public/avatars"
os.makedirs(OUT_DIR, exist_ok=True)

AVATARS = [
    {
        "id": "anna",
        "initials": "А",
        "name": "Анна К.",
        "skin": "#F5C5A3",
        "hair": "#4A2C0A",
        "bg": "#E8F4F7",
        "accent": "#00B8FF"
    },
    {
        "id": "sofia",
        "initials": "С",
        "name": "София М.",
        "skin": "#FDDCB5",
        "hair": "#C8A05A",
        "bg": "#F0F8E8",
        "accent": "#3FCFE6"
    },
    {
        "id": "leila",
        "initials": "Л",
        "name": "Лейла Г.",
        "skin": "#D4956A",
        "hair": "#1A0A00",
        "bg": "#FFF0E8",
        "accent": "#FF8A68"
    },
    {
        "id": "marina",
        "initials": "М",
        "name": "Марина Т.",
        "skin": "#F0C090",
        "hair": "#2D1B00",
        "bg": "#F0E8FF",
        "accent": "#00B8FF"
    },
    {
        "id": "yulia",
        "initials": "Ю",
        "name": "Юлия В.",
        "skin": "#FFD5B5",
        "hair": "#7A4820",
        "bg": "#E8F0FF",
        "accent": "#3FCFE6"
    },
]

def make_avatar_svg(av):
    skin = av["skin"]
    hair = av["hair"]
    bg = av["bg"]
    accent = av["accent"]

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">
  <defs>
    <clipPath id="circle-{av['id']}">
      <circle cx="60" cy="60" r="58"/>
    </clipPath>
    <radialGradient id="bg-{av['id']}" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0.6"/>
    </radialGradient>
    <linearGradient id="skin-{av['id']}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{skin}"/>
      <stop offset="100%" stop-color="{skin}" stop-opacity="0.85"/>
    </linearGradient>
  </defs>
  <!-- Background -->
  <circle cx="60" cy="60" r="60" fill="url(#bg-{av['id']})"/>
  <g clip-path="url(#circle-{av['id']})">
    <!-- Body/shoulders -->
    <ellipse cx="60" cy="115" rx="40" ry="25" fill="{skin}" opacity="0.9"/>
    <!-- Neck -->
    <rect x="52" y="80" width="16" height="20" rx="4" fill="url(#skin-{av['id']})"/>
    <!-- Head -->
    <ellipse cx="60" cy="62" rx="26" ry="30" fill="url(#skin-{av['id']})"/>
    <!-- Hair -->
    <ellipse cx="60" cy="42" rx="27" ry="20" fill="{hair}"/>
    <ellipse cx="60" cy="34" rx="24" ry="16" fill="{hair}"/>
    <!-- Side hair -->
    <ellipse cx="35" cy="58" rx="10" ry="20" fill="{hair}"/>
    <ellipse cx="85" cy="58" rx="10" ry="20" fill="{hair}"/>
    <!-- Eyes -->
    <ellipse cx="51" cy="62" rx="5" ry="4" fill="white"/>
    <ellipse cx="51" cy="62" rx="3.5" ry="3" fill="#2D1B00"/>
    <circle cx="52" cy="61" r="1" fill="white"/>
    <ellipse cx="69" cy="62" rx="5" ry="4" fill="white"/>
    <ellipse cx="69" cy="62" rx="3.5" ry="3" fill="#2D1B00"/>
    <circle cx="70" cy="61" r="1" fill="white"/>
    <!-- Eyebrows -->
    <path d="M46 56 Q51 53 56 55" stroke="{hair}" stroke-width="2" fill="none" stroke-linecap="round"/>
    <path d="M64 55 Q69 53 74 56" stroke="{hair}" stroke-width="2" fill="none" stroke-linecap="round"/>
    <!-- Nose -->
    <path d="M60 66 Q57 73 59 75 Q60 76 61 75 Q63 73 60 66" fill="{skin}" stroke="{hair}" stroke-width="0.8" stroke-opacity="0.3"/>
    <!-- Smile -->
    <path d="M53 80 Q60 86 67 80" stroke="{hair}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-opacity="0.6"/>
  </g>
  <!-- Border ring with brand color -->
  <circle cx="60" cy="60" r="58" fill="none" stroke="{accent}" stroke-width="3" opacity="0.6"/>
  <!-- Verified checkmark -->
  <circle cx="97" cy="97" r="12" fill="{accent}"/>
  <path d="M91 97 L95 102 L103 93" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

for av in AVATARS:
    path = os.path.join(OUT_DIR, f"{av['id']}.svg")
    with open(path, "w") as f:
        f.write(make_avatar_svg(av))
    print(f"  Created {path}")

print("Done.")
