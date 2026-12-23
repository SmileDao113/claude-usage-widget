#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude 사용량 위젯 (Windows / 표준 라이브러리 전용)

무엇을 하는가
  ~/.claude/.credentials.json 에 있는 Claude Code OAuth 액세스 토큰을 읽어서
  https://api.anthropic.com/api/oauth/usage 를 주기적으로 호출하고,
  5시간 / 7일 사용률을 항상 위에 떠 있는 작은 창에 표시합니다.

V12.9 에서 바뀐 점
  - 페이스 표시 '연한 영역': 예상보다 많이 쓰면 예상 위치를 넘친 부분만
    다른 색(붉은 경고색, 막대가 붉은 계열이면 노란 경고색)으로 칠합니다.

V12.8 에서 바뀐 점
  - 페이스 표시: 지금까지 시간이 얼마나 지났는지 막대와 링에 표시합니다.
    우클릭 → 페이스 표시에서 연한 영역(기본)·선만·끄기 중 고릅니다.
    카드에는 '5시간 중 1시간 48분'처럼 경과 시간과 사용 속도에 대한 한 줄 판정이 나옵니다.
    리셋 전에 소진될 것 같으면 어느 항목이 언제쯤 소진될지도 보여줍니다.
  - 세션별 사용량: 이 PC의 Claude Code·데스크톱 Code 탭 기록으로 선택한 창 안에서
    세션별 비중을 추정합니다. 우클릭 → 세션별 사용량에서 기준 창·표시 개수·Claude 외 모델
    표시 여부를 고릅니다. Claude 외 모델은 기본으로 숨깁니다.
    웹·폰·다른 PC 기록은 빠지며, 비중은 실제 한도 차감량이 아니라 API 단가에 따른 추정치입니다.
  - 상세 카드를 간결하게 바꿨습니다. 자동 채팅 줄과 '기준 · 우클릭 메뉴' 줄을 뺐습니다.
    자동 채팅 상태는 우클릭 → 자동 채팅에서 봅니다. 세션 목록은 카드 아래쪽 화살표로 열고 닫습니다.

V12.7 에서 바뀐 점
  - 프로그램 하나(ClaudeUsageWidget.exe)로 나옵니다. 파이썬·Pillow 설치가 필요 없습니다.
    이 .py 도 그대로 쓸 수 있고, .py 로 쓰면 업데이트도 .py 로 받습니다.
  - 업데이트할 때 기본으로 백업(.bak)을 남기지 않습니다. 설치하는 동안만 .old 로 두었다가
    새 버전이 뜨면 지웁니다. 남기려면 우클릭 → 업데이트 → 이전 버전 남기기.
  - 업데이트는 서명된 목록(manifest.txt: 버전 + 파일별 SHA-256)으로 확인합니다.
  - 설명서 열기: exe 안에 든 설명서를 이 PC 의 PDF 프로그램으로 바로 엽니다.
    없으면 저장소에서 받아(목록과 대조) 엽니다. 브라우저의 깃허브 페이지로 가지 않습니다.
  - 자동 채팅: 직접 보내면 결과 창이 뜨고, 카드에 최근 결과가 보입니다.

V12.6 에서 바뀐 점
  - 자동 채팅: 5시간 창은 첫 메시지 때부터 시작되므로, 정해 둔 시각에 아주 짧은 메시지를
    Claude Code(-p, Haiku, 도구 없음, 짧은 시스템 프롬프트)로 보내 창을 미리 시작시킵니다.
    '매일 기준 시각부터 N시간마다' 또는 '직접 정한 시각' 중에서 고릅니다. 기본은 꺼짐.
    5시간 창이 이미 진행 중이면 보내지 않습니다(설정으로 끌 수 있음). 우클릭 → 자동 채팅.
  - 설명서 열기: 우클릭 → 설명서 열기. 위젯 폴더에 이 버전의 PDF 가 있으면 그 파일을,
    없으면(업데이트로 코드만 바뀐 경우) 저장소의 최신 설명서를 브라우저로 엽니다.

V12.5 에서 바뀐 점
  - 업데이트: 12시간마다 깃허브 공개 저장소(UPDATE_REPO)의 release 폴더에 새 버전이 있는지
    확인해 알려줍니다. 설치는 우클릭 → 새 버전 설치하기 를 눌렀을 때만 합니다.
  - 받은 파일은 배포자의 서명 키(UPDATE_SIGNERS)로 서명돼 있어야만 설치합니다. 서명이 틀리거나,
    지금보다 옛 버전이거나, 문법 오류가 있으면 설치하지 않습니다.
  - 설치 전 파일은 .bak 로 남고, 새 버전이 제대로 뜨지 않으면 자동으로 되돌립니다.
    우클릭 → 업데이트 → 이전 버전으로 되돌리기 로 직접 돌아갈 수도 있습니다.

V12.4 에서 바뀐 점
  - 로그아웃이 아닌데 로그인 창이 뜨던 문제를 고쳤습니다. 이제 자격증명 파일로 로그아웃이
    확실할 때(토큰이 비었거나, 갱신 토큰이 만료됐거나, 파일이 없을 때)만 창을 자동으로 엽니다.
    그 밖의 인증 실패는 조용히 다시 시도하고, 계속 안 되면 클릭을 안내만 합니다.
  - 토큰 갱신 명령을 claude mcp list 하나로 바꿨습니다. nudge_cli 설명을 참고하세요.

V12.3 에서 바뀐 점
  - 글자 테두리: 배경이 투명할 때 검정 글씨에 또렷한 흰 테두리를 둘러 어두운 바탕화면에서도
    읽힙니다 (흰 글씨를 고르면 검은 테두리). 우클릭 → 배경 투명도 → 글자 테두리 로 끄고 켭니다.

V12.2 에서 바뀐 점
  - 배경을 투명하게 하면 글자 뒤 흰 번짐 대신 진한 검정 글씨로 보입니다.
    우클릭 → 배경 투명도 → '투명할 때 글자' 에서 흰 글씨·원래 방식으로 바꿀 수 있습니다.
  - 듀얼 링 가운데에 5시간 리셋까지 남은 시간이 나옵니다.
  - 원형에서 링 크기와 상세 카드 크기를 따로 정합니다 (우클릭 → 상세 카드 크기,
    카드 위 Ctrl+휠, 카드 모서리 끌기).

V12.1 에서 바뀐 점
  - 매끄러운 테두리: 창을 픽셀 단위 투명도로 그리고(UpdateLayeredWindow) 화면 배율에
    맞춰 실제 해상도로 그려서, 원 가장자리가 울퉁불퉁하던 문제를 없앴습니다.
  - 색상 선택: 우클릭 → 색상. 기본 다크, Claude 아이보리, 파스텔 4종.
  - 배경 투명도: 이제 배경만 투명해지고 글자·막대·링은 그대로 선명합니다.
    완전 투명으로 하면 글자와 막대만 바탕화면 위에 떠 있습니다.
  - 원형에서 마우스를 치우면 상세 카드가 바로 닫힙니다.
  - Pillow 가 필요합니다 (python -m pip install pillow).

V12 에서 바뀐 점
  - 토큰 자동 갱신: 액세스 토큰(8시간짜리)이 만료되기 직전이나 401 이 나면
    Claude Code 를 화면 없이 잠깐 실행해 갱신시키고 다시 조회합니다.
    (갱신 토큰 자체는 갱신해도 연장되지 않고, 로그인 후 약 30일이 지나면 다시 로그인해야 합니다.)
  - 로그인 풀림 자동 처리: 로그아웃이면 'claude auth login' 창을 한 번 띄웁니다.
    브라우저에서 로그인만 하면 위젯이 자격증명 파일 변화를 보고 바로 다시 연결합니다.
  - 크기 조절: 우클릭 → 크기, Ctrl+휠, 또는 오른쪽 아래 모서리를 끌어서.
  - 디자인 선택: 우클릭 → 디자인. 클래식(기존) 외에 원형 디자인 4가지.
    원형은 마우스를 가까이 대면 상세 카드가 열리고, 클릭하면 고정됩니다.

무엇을 하지 않는가
  - 외부 패키지는 Pillow(그림 그리기) 하나만 씁니다. 스스로 설치하지는 않습니다.
  - 자격증명 파일에 쓰기를 하지 않습니다 (읽기 전용. 갱신은 Claude Code 가 합니다).
  - api.anthropic.com(사용량)과 raw.githubusercontent.com(업데이트 확인) 외에는 접속하지 않습니다.
    업데이트 확인 때 보내는 것은 위젯 버전뿐입니다. 사용량·토큰은 깃허브로 가지 않습니다.
  - 세션별 사용량은 이 PC의 Claude Code 기록(~/.claude/projects)과 데스크톱 세션 제목을
    읽어 계산합니다. 토큰 수·모델명·제목을 쓰고, 대화 본문은 분석하거나 보관하지 않습니다.
    집계에 필요한 시각·식별자와 제목이 없을 때 쓸 폴더 이름도 이 PC에서만 처리합니다.
    세션 기록과 집계 결과는 어디에도 보내지 않으며, 이 기능에 새 네트워크 접속은 없습니다.
  - 텔레메트리가 없습니다. 업데이트는 알림만 하고, 누를 때만 서명을 확인해 설치합니다.
  - 자동 채팅을 켜지 않으면 Claude 에 메시지를 보내지 않습니다. 켜면 정한 시각에만
    Claude Code 를 통해 짧은 메시지를 보냅니다(사용량을 아주 조금 씁니다).

사용법
  python claude_usage_widget.py              위젯 실행
  pythonw claude_usage_widget.py             콘솔 창 없이 실행 (권장)
  python claude_usage_widget.py --find       로그인 정보 위치 진단
  python claude_usage_widget.py --keys       자격증명 파일 구조 진단 (값은 가림)
  python claude_usage_widget.py --dump       API 원본 응답 출력 (진단용)
  python claude_usage_widget.py --sessions   이 PC의 최근 5시간·7일 세션 상위 10개 (오프라인)
  python claude_usage_widget.py --check-update   새 버전이 있는지만 확인
  python claude_usage_widget.py --update         새 버전을 받아 서명 확인 후 설치
  python claude_usage_widget.py --install-startup            윈도우 시작 시 자동 실행 등록
  python claude_usage_widget.py --install-startup --delay 60 로그인 60초 후 실행하도록 등록
  python claude_usage_widget.py --remove-startup     자동 실행 해제

주의
  /api/oauth/usage 는 Anthropic이 공식 문서화한 엔드포인트가 아닙니다.
  응답 형식이 바뀌면 --dump 로 확인한 뒤 LABELS / extract_gauges 를 고치면 됩니다.
  또한 User-Agent 를 claude-code/<버전> 으로 보내지 않으면 즉시 429가 나므로
  폴링 간격은 180초 미만으로 내리지 않도록 막아두었습니다.
"""

import colorsys
import datetime as _su_dt
import hashlib
import json
import math
import ntpath
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import NamedTuple, Optional

APP_NAME = "ClaudeUsageWidget"
USAGE_URL = "https://api.anthropic.com/api/oauth/usage"
BETA_HEADER = "oauth-2025-04-20"
FALLBACK_CLI_VERSION = "2.0.0"

MIN_INTERVAL = 180          # 초. 이보다 짧게 폴링하면 429에 걸립니다.
DEFAULT_INTERVAL = 300
MAX_BACKOFF = 1800
MIN_ALPHA = 0.0           # 배경만 투명해지고 글자·막대는 남으므로 0 까지 허용합니다.
REFRESH_MARGIN = 120      # 초. 액세스 토큰 만료 이만큼 전부터 갱신을 유도합니다.
LOGIN_RETRY = 900         # 초. 로그인이 풀린 동안 이 간격으로 회복을 다시 시도합니다.
LOGIN_PROMPT_AFTER = 3    # 번. 갱신이 이만큼 연달아 실패하면 로그인 클릭을 안내합니다.
# 토큰 갱신을 유도하는 Claude Code 명령. 바꾸기 전에 nudge_cli 설명을 꼭 읽으세요.
REFRESH_COMMAND = ("mcp", "list")
REFRESH_TIMEOUT = 60      # 초. 갱신 명령을 이만큼 기다립니다.

# 업데이트. 배포할 때 이 번호를 올리고 release_widget.py 로 서명해 올립니다.
APP_VERSION = "12.9"
# exe 로 묶여 실행 중인지(PyInstaller). exe 면 exe 를, 아니면 이 .py 를 업데이트합니다.
FROZEN = bool(getattr(sys, "frozen", False))
EXE_NAME = "ClaudeUsageWidget.exe"
UPDATE_REPO = "SmileDao113/claude-usage-widget"   # 공개 저장소여야 합니다.
UPDATE_BRANCH = "main"
UPDATE_DIR = "release"
UPDATE_FILE = "claude_usage_widget.py"   # V12.5·12.6 은 이 파일과 .sig 로 업데이트합니다.
UPDATE_VERSION_FILE = "version.txt"
# V12.7 부터: 버전과 각 파일의 SHA-256 을 적은 목록에 서명하고, 받은 파일을 목록과 대조합니다.
# exe 안에서는 버전 번호를 읽을 수 없으므로, 버전도 서명된 목록에서 읽어야 되돌리기 공격을 막습니다.
UPDATE_MANIFEST = "manifest.txt"
UPDATE_NAMESPACE = "claude-usage-widget"     # 서명 용도. 다른 용도의 서명을 재사용하지 못하게 합니다.
UPDATE_IDENTITY = "widget-release"
# 이 키로 서명된 파일만 설치합니다. 비밀 키는 배포하는 PC 의 ~/.ssh/claude_widget_release 에만 있습니다.
# 키를 바꿀 때는 새 키를 여기에 추가한 버전을 옛 키로 먼저 배포한 다음 옛 키를 지우세요.
UPDATE_SIGNERS = (
    "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEwws+tw6+asO7A0rde6efZvaFDv5l0ZtM82bCq40V2o",
)
UPDATE_CHECK_EVERY = 12 * 3600   # 초. 자동 확인 간격.
UPDATE_FIRST_DELAY = 60          # 초. 켜고 나서 첫 확인까지.
UPDATE_START_TIMEOUT = 25        # 초. 새 버전이 이 안에 뜨지 않으면 이전 버전으로 되돌립니다.
UPDATE_MAX_BYTES = 120_000_000
# 설명서. exe 에는 안에 들어 있고, .py 는 같은 폴더의 PDF 를 씁니다. 둘 다 없으면 저장소에서
# 받아(서명된 목록과 대조) 이 PC 의 PDF 프로그램으로 엽니다.
MANUAL_LOCAL = "Claude_사용량_위젯_설명서_V{version}.pdf"
MANUAL_RELEASE = "설명서.pdf"

# 자동 채팅. 5시간 창은 첫 메시지를 보낸 때부터 시작되므로, 정한 시각에 아주 짧은 메시지를
# 보내 창을 미리 시작시킵니다. 가장 가벼운 모델과 짧은 시스템 프롬프트로 사용량을 최소로 씁니다.
AUTO_CHAT_MODEL = "haiku"
AUTO_CHAT_SYSTEM = "Reply with one short word."
AUTO_CHAT_DEFAULT = {"mode": "off", "start": "07:00", "every": 5,
                     "times": ["07:00", "12:00", "17:00"], "skip_active": True, "message": "안녕"}
AUTO_CHAT_GRACE = 30 * 60     # 초. 절전 등으로 예정 시각을 놓쳤을 때 이 안이면 늦게라도 보냅니다.
AUTO_CHAT_TIMEOUT = 120       # 초.
# 이 환경변수가 있으면 Claude Code 가 구독 대신 API 요금이나 클라우드로 보내 5시간 창이
# 시작되지 않고 돈이 나갈 수 있어, 자동 채팅을 보낼 때만 빼고 실행합니다.
AUTO_CHAT_STRIP_ENV = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CODE_USE_BEDROCK",
                       "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY")
# 새 버전이 제대로 떴다는 표시를 남길 파일 경로를 이 환경변수로 넘깁니다.
UPDATE_MARKER_ENV = "CLAUDE_WIDGET_UPDATE_MARKER"
# 시험용: 1 이면 켜자마자 업데이트를 확인하고, 새 버전이 있으면 묻지 않고 설치합니다.
UPDATE_TEST_ENV = "CLAUDE_WIDGET_TEST_AUTOINSTALL"

WIDTH = 250
BG = "#12141a"
BORDER = "#2b3040"
FG = "#e7e9ee"
DIM = "#7b8496"
TRACK = "#242938"
OK = "#5fd68a"
WARN = "#f0c05a"
DANGER = "#f0705a"
ERR = "#f0705a"

UI_FONT = "Malgun Gothic"   # 윈도우 기본 한글 폰트
NUM_FONT = "Consolas"

CREATE_NO_WINDOW = 0x08000000 if os.name == "nt" else 0
CREATE_NEW_CONSOLE = 0x00000010 if os.name == "nt" else 0

LABELS = {
    "five_hour": "5시간",
    "seven_day": "7일",
    "seven_day_opus": "Opus 7일",
    "seven_day_sonnet": "Sonnet 7일",
    "seven_day_haiku": "Haiku 7일",
    "seven_day_fable": "Fable 7일",
    "scoped_fable": "Fable 7일",
    "weekly_scoped": "모델별 7일",
    "seven_day_mythos": "Mythos 7일",
    "five_hour_opus": "Opus 5시간",
    "five_hour_fable": "Fable 5시간",
    "fable": "Fable",
    "opus": "Opus",
    "sonnet": "Sonnet",
    "haiku": "Haiku",
    "seven_day_oauth_apps": "앱 7일",
    "session": "세션",
    "weekly": "주간",
}
PRIORITY = ["five_hour", "session", "seven_day", "weekly"]
# 처음 쓰는 사람에게 기본으로 숨기는 항목. 앱별·내부 코드네임 항목이라 보통 필요 없습니다.
# 우클릭 → 표시 항목에서 다시 켤 수 있습니다.
DEFAULT_HIDDEN = ("chat", "claude_code", "cowork", "iguana_necktie", "nimbus_quill", "other")
# 모델별(scoped_) 항목은 위 기본 항목 다음, 코드네임 항목보다 앞에 옵니다.

# 서버가 새 항목을 추가하면 여기 없는 키로 나타납니다. 그때는
#   python claude_usage_widget.py --dump
# 으로 실제 키를 확인한 뒤, config.json 의 "labels" 에 이름을 지정하거나
# "hidden" 에 넣어 숨길 수 있습니다. 예:
#   "labels": {"nimbus_quill": "정체불명"},
#   "hidden": ["seven_day_oauth_apps"]


class WidgetError(Exception):
    """사용자에게 그대로 보여줄 수 있는 오류."""


# ---------------------------------------------------------------- 설정 파일

def config_dir() -> Path:
    override = os.environ.get("CLAUDE_WIDGET_CONFIG_DIR")   # 시험용으로 설정을 따로 둘 때
    if override:
        return Path(override)
    base = os.environ.get("APPDATA")
    root = Path(base) if base else Path.home() / ".config"
    return root / APP_NAME


def log_error(message: str) -> None:
    """부팅 시 조용히 죽는 경우를 추적하기 위한 기록."""
    try:
        config_dir().mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(config_dir() / 'error.log', 'a', encoding='utf-8') as fh:
            fh.write(f'[{stamp}] {message}\n')
    except OSError:
        pass


def load_config() -> dict:
    cfg = {"x": None, "y": None, "alpha": 0.93, "interval": DEFAULT_INTERVAL,
           "topmost": True, "startup_delay": 0, "labels": {}, "hidden": list(DEFAULT_HIDDEN),
           "design": "classic", "palette": None, "scales": {}, "card_scales": {},
           "clear_text": "black", "text_outline": True,
           "ring_keys": ["five_hour", "seven_day"],
           "pace_style": "shade", "sessions_show": True, "sessions_window": "five_hour",
           "sessions_count": 3, "sessions_other": False, "sessions_open": False,
           "hover_open": True, "hover_distance": 16, "auto_login": True,
           "auto_update": True, "update_keep_backup": False, "auto_chat": dict(AUTO_CHAT_DEFAULT),
           "auto_chat_last": 0.0, "auto_chat_result": ""}
    path = config_dir() / "config.json"
    try:
        with open(path, encoding="utf-8") as fh:
            saved = json.load(fh)
        if isinstance(saved, dict):
            cfg.update({k: v for k, v in saved.items() if k in cfg})
    except (OSError, ValueError):
        pass
    if not isinstance(cfg.get("labels"), dict):
        cfg["labels"] = {}
    if not isinstance(cfg.get("hidden"), list):
        cfg["hidden"] = []
    if not isinstance(cfg.get("scales"), dict):
        cfg["scales"] = {}
    if not isinstance(cfg.get("card_scales"), dict):
        cfg["card_scales"] = {}
    if not isinstance(cfg.get("ring_keys"), list):
        cfg["ring_keys"] = ["five_hour", "seven_day"]
    if cfg["pace_style"] not in ("shade", "line", "off"):
        cfg["pace_style"] = "shade"
    if cfg["sessions_window"] not in ("five_hour", "seven_day"):
        cfg["sessions_window"] = "five_hour"
    if not isinstance(cfg["sessions_count"], int) or cfg["sessions_count"] not in (3, 5, 8):
        cfg["sessions_count"] = 3
    for key, default in (("sessions_show", True), ("sessions_other", False), ("sessions_open", False)):
        if not isinstance(cfg[key], bool):
            cfg[key] = default
    cfg["auto_chat"] = clean_auto_chat(cfg.get("auto_chat"))
    try:
        cfg["auto_chat_last"] = float(cfg.get("auto_chat_last") or 0)
    except (TypeError, ValueError):
        cfg["auto_chat_last"] = 0.0
    cfg["interval"] = max(MIN_INTERVAL, int(cfg.get("interval") or DEFAULT_INTERVAL))
    try:
        cfg["alpha"] = max(MIN_ALPHA, min(1.0, float(cfg.get("alpha", 0.93))))
    except (TypeError, ValueError):
        cfg["alpha"] = 0.93
    return cfg


def save_config(cfg: dict) -> None:
    try:
        config_dir().mkdir(parents=True, exist_ok=True)
        with open(config_dir() / "config.json", "w", encoding="utf-8") as fh:
            json.dump(cfg, fh, indent=2)
    except OSError:
        pass


# ------------------------------------------------------------- 자격증명 읽기

def run_with_deadline(func, seconds, fallback):
    """UNC 경로 조회처럼 무한정 멈출 수 있는 작업에 시간 제한을 겁니다."""
    box = []
    worker = threading.Thread(target=lambda: box.append(func()), daemon=True)
    worker.start()
    worker.join(seconds)
    return box[0] if box else fallback


def path_is_file(path, seconds=3.0) -> bool:
    def probe():
        try:
            return path.is_file()
        except OSError:
            return False
    return bool(run_with_deadline(probe, seconds, False))


def wsl_candidates() -> list:
    """WSL 안에 설치된 Claude Code 의 자격증명 경로를 찾습니다. 느리면 포기합니다."""
    if os.name != "nt":
        return []
    wsl = shutil.which("wsl")
    if not wsl:
        return []

    def scan():
        try:
            proc = subprocess.run([wsl, "-l", "-q"], capture_output=True, timeout=8,
                                  creationflags=CREATE_NO_WINDOW)
            listing = proc.stdout.decode("utf-16-le", "ignore")
        except (OSError, subprocess.SubprocessError):
            return []

        paths = []
        for distro in (line.strip() for line in listing.splitlines()):
            if not distro:
                continue
            root = Path(f"\\\\wsl.localhost\\{distro}")
            paths.append(root / "root" / ".claude" / ".credentials.json")
            home = root / "home"
            try:
                if home.is_dir():
                    paths.extend(child / ".claude" / ".credentials.json"
                                 for child in home.iterdir() if child.is_dir())
            except OSError:
                pass
        return paths

    return run_with_deadline(scan, 15.0, []) or []


def local_candidates() -> list:
    paths = []
    config_dir = os.environ.get("CLAUDE_CONFIG_DIR")
    if config_dir:
        paths.append(Path(config_dir) / ".credentials.json")
    profile = os.environ.get("USERPROFILE")
    if profile:
        paths.append(Path(profile) / ".claude" / ".credentials.json")
    try:
        paths.append(Path.home() / ".claude" / ".credentials.json")
    except (OSError, RuntimeError):
        pass
    return dedupe(paths)


def dedupe(paths) -> list:
    unique, seen = [], set()
    for path in paths:
        key = str(path).lower()
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def candidate_paths(include_wsl=True) -> list:
    """자격증명이 있을 수 있는 모든 위치를 우선순위대로."""
    paths = local_candidates()
    if include_wsl:
        paths = paths + wsl_candidates()
    return dedupe(paths)


def find_credentials():
    for path in local_candidates():
        if path_is_file(path):
            return path
    for path in wsl_candidates():
        if path_is_file(path):
            return path
    return None


TOKEN_KEYS = ("accesstoken", "access_token", "token", "bearer")
# Claude Code 는 이 환경변수가 있으면 자격증명 파일 대신 그 값을 씁니다.
# 그러면 파일에는 메타데이터만 남고 토큰 자리는 비어 있게 됩니다.
TOKEN_ENV_VARS = ("CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CODE_ACCESS_TOKEN")


def token_from_env():
    for name in TOKEN_ENV_VARS:
        value = (os.environ.get(name) or "").strip()
        if value:
            return name, value
    return None, None


def deep_find_token(node, depth=0):
    """중첩 구조 어디에 있든 액세스 토큰처럼 보이는 값을 찾습니다.

    Claude Code 버전에 따라 파일 형태가 달라서 최상위만 보면 놓칩니다.
    """
    if depth > 6:
        return None
    if isinstance(node, dict):
        for key, value in node.items():
            flat = str(key).lower().replace("_", "")
            if isinstance(value, str) and value.strip():
                if flat in ("accesstoken", "token", "bearer") or flat.endswith("accesstoken"):
                    if "refresh" not in flat:
                        return value.strip()
        for value in node.values():
            if isinstance(value, (dict, list)):
                found = deep_find_token(value, depth + 1)
                if found:
                    return found
    elif isinstance(node, list):
        for value in node:
            found = deep_find_token(value, depth + 1)
            if found:
                return found
    return None


def describe_structure(node, depth=0, prefix=""):
    """값은 가리고 키 구조만 보여줍니다. 진단 출력에 씁니다."""
    lines = []
    if depth > 4:
        return lines
    if isinstance(node, dict):
        for key, value in node.items():
            if isinstance(value, dict):
                lines.append(f"{prefix}{key}: {{...}}")
                lines.extend(describe_structure(value, depth + 1, prefix + "  "))
            elif isinstance(value, list):
                lines.append(f"{prefix}{key}: [{len(value)}개]")
            elif isinstance(value, str):
                lines.append(f"{prefix}{key}: 문자열 {len(value)}자")
            else:
                lines.append(f"{prefix}{key}: {type(value).__name__}")
    return lines


_credentials_path = None


def read_credentials():
    global _credentials_path
    path = find_credentials()
    _credentials_path = path
    if path is None:
        checked = "\n".join(f"  · {p}" for p in local_candidates())
        raise WidgetError(
            "Claude Code 로그인 정보를 찾지 못했습니다.\n"
            "터미널에서 claude 를 한 번 실행해 로그인한 뒤 다시 시도하세요.\n\n"
            f"확인한 경로:\n{checked}"
        )
    # Claude Code 가 파일을 쓰는 순간에 읽으면 비어 있거나 잘려 보일 수 있어 잠깐 다시 읽습니다.
    for attempt in range(3):
        if attempt:
            time.sleep(0.2)
        try:
            with open(path, encoding="utf-8") as fh:
                content = fh.read().strip()
            if content:
                return path, json.loads(content)
            problem = WidgetError(
                f"자격증명 파일이 비어 있습니다.\n{path}\n\n"
                "터미널에서 claude 를 실행하고 /login 으로 다시 로그인해 주세요."
            )
        except OSError as exc:
            problem = WidgetError(f"자격증명 파일을 읽지 못했습니다: {exc}")
        except ValueError as exc:
            problem = WidgetError(
                f"자격증명 파일이 JSON 형식이 아닙니다.\n{path}\n\n"
                "윈도우 자격 증명 관리자에 저장됐을 수 있습니다.\n"
                f"(자세히: {exc})"
            )
    raise problem


def load_token() -> str:
    name, value = token_from_env()
    if value:
        return value              # 환경변수가 파일보다 우선입니다.

    path, data = read_credentials()

    oauth = data.get("claudeAiOauth") if isinstance(data, dict) else None
    if not isinstance(oauth, dict):
        oauth = data if isinstance(data, dict) else {}
    token = oauth.get("accessToken") or oauth.get("access_token")

    if not token:
        token = deep_find_token(data)   # 구조가 바뀐 경우를 대비한 재탐색

    if not token:
        structure = "\n".join("  " + line for line in describe_structure(data)[:12])
        log_error(f"토큰 없음. 파일: {path}\n구조:\n{structure}")
        raise WidgetError(
            "자격증명 파일의 토큰 자리가 비어 있습니다.\n"
            f"{path}\n\n"
            "터미널에서 다음을 실행해 주세요:\n"
            "  claude   →  /login   →  로그인 후 Ctrl+C\n\n"
            "그 후에도 같다면 --keys 로 다시 확인해 주세요."
        )
    return str(token)


def token_expiry():
    """액세스 토큰의 만료 시각. 알 수 없으면 None."""
    try:
        _path, data = read_credentials()
    except WidgetError:
        return None
    oauth = data.get("claudeAiOauth") if isinstance(data, dict) else None
    if not isinstance(oauth, dict):
        oauth = data if isinstance(data, dict) else {}
    return parse_reset(oauth.get("expiresAt") or oauth.get("expires_at"))


class LoginRequired(WidgetError):
    """로그아웃이 확실한 상태. 로그인 창을 띄워도 됩니다."""


class RefreshPending(WidgetError):
    """인증은 실패했지만 로그아웃이 확실하지 않은 상태. 로그인 창을 자동으로 띄우면 안 됩니다."""


def logged_out_reason():
    """로그아웃이 확실할 때만 그 이유를 돌려줍니다. 아니거나 판단할 수 없으면 None.

    401 만으로는 로그아웃이라고 할 수 없습니다. 액세스 토큰(8시간)이 만료됐을 뿐이어도
    401 이 나기 때문입니다. 'claude auth status' 도 근거가 못 됩니다. 만료 여부를 묻지 않고
    파일에 토큰이 있으면 loggedIn: true 를 돌려줍니다. 그래서 자격증명 파일로만 판단합니다.
    """
    if token_from_env()[1]:
        return None               # 환경변수 토큰은 파일과 무관합니다.

    def check():
        if find_credentials() is None:
            return "로그인 파일 없음"
        try:
            _path, data = read_credentials()
        except WidgetError:
            return None           # 파일이 깨졌거나 잠겼을 수 있어 로그아웃이라 단정하지 않습니다.
        oauth = data.get("claudeAiOauth") if isinstance(data, dict) else None
        if not isinstance(oauth, dict):
            oauth = data if isinstance(data, dict) else {}
        # 갱신 토큰을 서버가 거절하면 Claude Code 가 두 토큰을 모두 비웁니다.
        if not (oauth.get("accessToken") or oauth.get("access_token")
                or oauth.get("refreshToken") or oauth.get("refresh_token")
                or deep_find_token(data)):   # 구조가 바뀌었을 뿐인 경우를 로그아웃으로 오해하지 않게
            return "토큰 없음"
        refresh_expiry = parse_reset(oauth.get("refreshTokenExpiresAt"))
        if refresh_expiry and refresh_expiry <= datetime.now(timezone.utc):
            return "갱신 토큰 만료"
        return None

    # 디스크가 바쁘면 파일이 잠깐 안 보일 수 있으니, 시간을 두고 두 번 다 그럴 때만 믿습니다.
    if check() is None:
        return None
    time.sleep(1.5)
    return check()


def token_needs_refresh(margin=REFRESH_MARGIN) -> bool:
    """파일의 액세스 토큰이 만료됐거나 곧 만료되는지. 알 수 없으면 False."""
    if token_from_env()[1]:
        return False              # 환경변수 토큰은 위젯이 갱신할 수 없습니다.
    expiry = token_expiry()
    if expiry is None:
        return False
    return (expiry - datetime.now(timezone.utc)).total_seconds() <= margin


_nudge_lock = threading.Lock()


def nudge_cli() -> bool:
    """Claude Code 를 한 번 실행해 토큰 갱신을 시키고, 파일에 저장될 때까지 기다립니다.

    Claude Code 는 실행될 때 토큰이 만료됐으면 스스로 갱신하고 파일에 씁니다.
    위젯이 직접 갱신하지 않는 이유: 갱신 토큰은 쓸 때마다 바뀌므로, 실행 중인
    Claude Code 와 동시에 갱신하면 한쪽이 로그아웃될 수 있습니다. Claude Code 는
    자기들끼리 잠금을 걸어 이 문제를 피하므로 갱신은 Claude Code 에 맡깁니다.

    명령은 아무거나 쓰면 안 됩니다 (Claude Code 2.1.293 에서 시험한 결과):
      auth status, plugin list : 갱신 요청을 보내 놓고 응답을 저장하기 전에 끝납니다.
                                 토큰만 소모되어 V12~12.3 의 가짜 로그인 창을 일으켰습니다.
      doctor                   : 응답이 늦으면 몇 초 만에 기다리기를 포기합니다.
      -p (프롬프트)             : 갱신은 되지만 사용량을 쓰고 5시간 창을 시작시킵니다.
      mcp list                 : 응답을 끝까지 기다렸다가 저장합니다. 이것을 씁니다.
    갱신 토큰을 두 번 보내면 서버가 거절할 수 있고, 그러면 Claude Code 가 로그인 정보를
    비웁니다. 그래서 다른 명령을 이어 붙여 재시도하지 않고 한 번만 실행합니다.

    돌려주는 값: 토큰이 이제 만료 상태가 아니면 True.
    """
    with _nudge_lock:
        if not token_needs_refresh():
            return True           # 그 사이 다른 Claude Code 가 갱신했으면 할 일이 없습니다.
        exe = claude_executable()
        if not exe:
            raise WidgetError("Claude Code 실행 파일을 찾지 못했습니다.\n"
                              "터미널에서 claude 를 한 번 실행해 주세요.")
        before = token_expiry()
        config_dir().mkdir(parents=True, exist_ok=True)
        try:
            # 프로젝트의 .mcp.json 을 건드리지 않도록 위젯 설정 폴더에서 실행합니다.
            proc = subprocess.Popen(cli_command(exe, *REFRESH_COMMAND), cwd=config_dir(),
                                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, creationflags=CREATE_NO_WINDOW)
        except OSError as exc:
            log_error(f"토큰 갱신 명령 실행 실패: {exc}")
            return False

        def renewed():
            current = token_expiry()
            return bool(current and before and current > before)

        # mcp list 는 갱신 뒤에 MCP 서버 점검까지 하므로, 저장을 확인하면 거기서 멈춥니다.
        deadline = time.time() + REFRESH_TIMEOUT
        refreshed = False
        while time.time() < deadline and proc.poll() is None and not refreshed:
            time.sleep(0.25)
            refreshed = renewed()
        refreshed = refreshed or renewed()
        if proc.poll() is None:
            if refreshed:
                time.sleep(1.0)   # Claude Code 가 갱신 잠금을 풀 시간을 줍니다.
            stop_process_tree(proc)
        log_error("토큰 자동 갱신 성공" if refreshed else "토큰 자동 갱신 실패")
        return refreshed


def fetch_with_recovery() -> dict:
    """사용량을 가져옵니다. 인증이 만료됐으면 Claude Code 로 갱신한 뒤 한 번 더 시도합니다.

    그래도 안 되면 로그아웃이 확실할 때만 LoginRequired, 그 밖에는 RefreshPending 을 냅니다.
    429 와 네트워크 오류는 그대로 올려 보냅니다.
    """
    nudged = token_needs_refresh()
    if nudged:
        try:
            nudge_cli()           # 만료 전에 미리 갱신해 401 자체를 피합니다.
        except WidgetError as exc:
            log_error(f"사전 갱신 실패: {exc}")

    try:
        return fetch_usage(load_token())
    except urllib.error.HTTPError as exc:
        if exc.code != 401:
            raise
        first_error = "인증이 만료됐습니다."
    except WidgetError as exc:
        first_error = str(exc)    # 토큰 자리가 비었거나 파일이 없음

    log_error(f"인증 회복 시도: {first_error.splitlines()[0]}")
    if not nudged:                # 방금 갱신을 시도했다면 또 돌려봐야 소용없습니다.
        nudge_cli()
    try:
        return fetch_usage(load_token())
    except urllib.error.HTTPError as exc:
        if exc.code != 401:
            raise
        failure = "인증이 만료됐습니다."
    except WidgetError as exc:
        failure = exc.args[0].splitlines()[0]

    reason = logged_out_reason()
    if reason:
        raise LoginRequired(f"로그인이 풀렸습니다. ({reason})")
    raise RefreshPending(f"토큰 갱신 대기: {failure}")


def refresh_token_via_cli():
    """메뉴의 '토큰 갱신' 용. 돌려주는 값: (성공 여부, 사람이 읽을 설명)"""
    try:
        fetch_with_recovery()
        return True, "정상입니다."
    except LoginRequired:
        return False, ("로그인이 풀렸습니다.\n"
                       "우클릭 → 다시 로그인 을 눌러 주세요.")
    except RefreshPending:
        return False, ("토큰을 아직 갱신하지 못했습니다. 위젯이 자동으로 다시 시도합니다.\n"
                       "계속 안 되면 우클릭 → 다시 로그인 을 눌러 주세요.")
    except WidgetError as exc:
        return False, str(exc)
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            minutes = max(1, retry_after_seconds(exc) // 60)
            return False, ("요청이 일시적으로 제한됐습니다 (HTTP 429).\n"
                           f"약 {minutes}분 기다린 뒤 다시 눌러 주세요.\n\n"
                           "인증 문제가 아니라 조회가 잦아서 생기는 제한입니다.\n"
                           "갱신 주기를 5분 이상으로 두면 덜 발생합니다.")
        return False, f"서버가 오류를 돌려줬습니다 (HTTP {exc.code})."
    except urllib.error.URLError as exc:
        return False, f"네트워크에 연결하지 못했습니다: {exc.reason}"
    except (ValueError, OSError) as exc:
        return False, str(exc)


def open_login_console():
    """새 콘솔 창에서 claude auth login 을 실행합니다.

    브라우저가 열리면 로그인만 하면 됩니다. 성공하면 창은 저절로 닫히고,
    위젯은 자격증명 파일이 바뀐 것을 보고 스스로 다시 연결합니다.
    """
    exe = claude_executable()
    if not exe:
        raise WidgetError("Claude Code 실행 파일을 찾지 못했습니다.")
    # cmd /c "..." 는 바깥 따옴표 한 쌍을 벗기고 안쪽을 그대로 실행합니다.
    command = f'cmd /c "title Claude 로그인 & "{exe}" auth login || pause"'
    subprocess.Popen(command, creationflags=CREATE_NEW_CONSOLE)


def credentials_mtime():
    """자격증명 파일의 수정 시각. 로그인 직후 바로 다시 연결하는 데 씁니다."""
    path = _credentials_path
    if path is None or str(path).startswith("\\\\"):
        return None               # WSL(UNC) 경로는 멈출 수 있어 감시하지 않습니다.
    try:
        return path.stat().st_mtime
    except OSError:
        return None


_cli_version = None


def cli_version() -> str:
    """User-Agent 에 넣을 Claude Code 버전. 없으면 기본값을 씁니다."""
    global _cli_version
    if _cli_version:
        return _cli_version
    exe = claude_executable()
    if exe:
        try:
            proc = run_cli(exe, "--version", timeout=30)
            match = re.search(r"(\d+\.\d+\.\d+)", (proc.stdout or "") + (proc.stderr or ""))
            if match:
                _cli_version = match.group(1)
            else:
                log_error(f"버전을 읽지 못했습니다: {proc.stdout!r} {proc.stderr!r}")
        except (OSError, subprocess.SubprocessError) as exc:
            log_error(f"버전 조회 실패: {exc}")
    _cli_version = _cli_version or FALLBACK_CLI_VERSION
    return _cli_version


# ------------------------------------------------------------------ API 호출

def fetch_usage(token: str) -> dict:
    request = urllib.request.Request(
        USAGE_URL,
        headers={
            "Authorization": f"Bearer {token}",
            "anthropic-beta": BETA_HEADER,
            # 이 User-Agent 가 없으면 공격적인 레이트리밋 버킷에 걸립니다.
            "User-Agent": f"claude-code/{cli_version()}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="GET",
    )
    with urllib.request.urlopen(request, timeout=25, context=ssl_context()) as response:
        return json.loads(response.read().decode("utf-8"))


def ssl_context():
    """인증서 검증은 그대로 하되, 파이썬 3.13+ 의 '엄격 모드'만 끕니다.

    백신·회사 프록시가 HTTPS 를 검사하며 끼워 넣는 인증서는 엄격 모드에서
    'Missing Authority Key Identifier' 로 거부되는 일이 많습니다.
    """
    import ssl
    context = ssl.create_default_context()
    context.verify_flags &= ~getattr(ssl, "VERIFY_X509_STRICT", 0)
    return context


def retry_after_seconds(error, default=600):
    """429 응답의 Retry-After 헤더를 초 단위로 읽습니다."""
    try:
        raw = error.headers.get("Retry-After") or error.headers.get("retry-after")
    except AttributeError:
        return default
    if not raw:
        return default
    try:
        return max(60, min(3600, int(float(str(raw).strip()))))
    except ValueError:
        return default


# ------------------------------------------------------------------ 업데이트
#
# 새 버전은 깃허브 공개 저장소의 release 폴더에서 받습니다. 받은 파일은 UPDATE_SIGNERS 의 키로
# 서명돼 있어야만 설치하므로, 저장소나 깃허브 계정이 털려도 서명 키 없이는 가짜 업데이트를
# 설치시킬 수 없습니다. 서명 확인은 윈도우에 기본으로 들어 있는 ssh-keygen 이 합니다.
# 설치는 사용자가 누를 때만 합니다. 자동으로는 새 버전이 있는지 확인해 알려주기만 합니다.

def parse_version(text):
    """'12.5' → (12, 5). 읽을 수 없으면 None."""
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)*)\s*", str(text or ""))
    return tuple(int(part) for part in match.group(1).split(".")) if match else None


def is_newer(version) -> bool:
    parsed = parse_version(version)
    return parsed is not None and parsed > parse_version(APP_VERSION)


def update_base_url() -> str:
    override = os.environ.get("CLAUDE_WIDGET_UPDATE_URL")   # 시험용. 서명 확인은 그대로 합니다.
    if override:
        return override.rstrip("/") + "/"
    return f"https://raw.githubusercontent.com/{UPDATE_REPO}/{UPDATE_BRANCH}/{UPDATE_DIR}/"


def download_update_file(name, limit) -> bytes:
    from urllib.parse import quote
    request = urllib.request.Request(update_base_url() + quote(name), headers={
        "User-Agent": f"{APP_NAME}/{APP_VERSION}", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=20, context=ssl_context()) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise WidgetError(f"업데이트 파일이 너무 큽니다: {name}")
    return data


def latest_version() -> str:
    """저장소에 올라온 최신 버전 번호. 서명 전 정보라 알림에만 쓰고, 설치 때 다시 확인합니다."""
    text = download_update_file(UPDATE_VERSION_FILE, 100).decode("utf-8", "replace").strip()
    if parse_version(text) is None:
        raise WidgetError(f"버전 정보를 읽지 못했습니다: {text[:20]!r}")
    return text


def ssh_keygen_path() -> str:
    builtin = Path(os.environ.get("WINDIR", r"C:\Windows")) / "System32" / "OpenSSH" / "ssh-keygen.exe"
    if builtin.is_file():
        return str(builtin)
    found = shutil.which("ssh-keygen")
    if found:
        return found
    raise WidgetError("서명을 확인할 ssh-keygen 이 없어 업데이트할 수 없습니다.\n"
                      "윈도우 설정 → 시스템 → 선택적 기능 → 'OpenSSH 클라이언트' 를 설치해 주세요.")


def verify_signature(content: bytes, signature: bytes) -> None:
    """content 가 UPDATE_SIGNERS 의 키로 서명됐는지 확인합니다. 아니면 WidgetError."""
    import tempfile
    with tempfile.TemporaryDirectory(prefix="claude-widget-update-") as folder:
        allowed = Path(folder) / "allowed_signers"
        allowed.write_text("".join(f"{UPDATE_IDENTITY} {key}\n" for key in UPDATE_SIGNERS),
                           encoding="ascii")
        sig = Path(folder) / "update.sig"
        sig.write_bytes(signature)
        try:
            proc = subprocess.run(
                [ssh_keygen_path(), "-Y", "verify", "-f", str(allowed), "-I", UPDATE_IDENTITY,
                 "-n", UPDATE_NAMESPACE, "-s", str(sig)],
                input=content, capture_output=True, timeout=30, creationflags=CREATE_NO_WINDOW)
        except (OSError, subprocess.SubprocessError) as exc:
            raise WidgetError(f"서명을 확인하지 못했습니다: {exc}") from exc
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or b"").decode("utf-8", "replace").strip()
        raise WidgetError("서명이 맞지 않아 설치하지 않았습니다.\n"
                          f"(누군가 파일을 바꿨거나 손상됐을 수 있습니다: {detail[:200]})")


def signed_version(content: bytes):
    match = re.search(rb'^APP_VERSION = "([0-9.]+)"', content, re.M)
    return match.group(1).decode("ascii") if match else None


def fetch_manifest() -> dict:
    """서명된 파일 목록을 받아 확인합니다. {"version": "12.7", "files": {이름: (sha256, 크기)}}"""
    content = download_update_file(UPDATE_MANIFEST, 20_000)
    signature = download_update_file(UPDATE_MANIFEST + ".sig", 10_000)
    verify_signature(content, signature)
    version, files = None, {}
    for line in content.decode("utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[0] == "version":
            version = parts[1]
        elif len(parts) == 3 and re.fullmatch(r"[0-9a-f]{64}", parts[1]) and parts[2].isdigit():
            files[parts[0]] = (parts[1], int(parts[2]))
    if parse_version(version) is None:
        raise WidgetError("서명된 목록에서 버전 번호를 찾지 못했습니다.")
    return {"version": version, "files": files}


def download_listed(manifest, name) -> bytes:
    """목록에 있는 파일을 받아 크기와 SHA-256 이 목록과 같은지 확인합니다."""
    if name not in manifest["files"]:
        raise WidgetError(f"저장소의 서명된 목록에 {name} 이 없습니다.")
    digest, size = manifest["files"][name]
    if size > UPDATE_MAX_BYTES:
        raise WidgetError(f"업데이트 파일이 너무 큽니다: {name}")
    data = download_update_file(name, size)
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise WidgetError("받은 파일이 서명된 목록과 달라 설치하지 않았습니다.\n"
                          "(누군가 파일을 바꿨거나, 받는 도중 손상됐을 수 있습니다)")
    return data


def fetch_verified_update():
    """새 버전을 받아 서명·버전·내용을 확인합니다. (버전, 내용) 을 돌려줍니다."""
    manifest = fetch_manifest()
    version = manifest["version"]     # 서명된 목록 안의 번호라 믿을 수 있습니다.
    if not is_newer(version):
        # 서명된 옛 버전을 '최신'으로 다시 올려 되돌리는 공격도 여기서 막힙니다.
        raise WidgetError(f"받은 버전({version})이 지금 버전({APP_VERSION})보다 새롭지 않습니다.")
    content = download_listed(manifest, EXE_NAME if FROZEN else UPDATE_FILE)
    if FROZEN:
        if content[:2] != b"MZ":
            raise WidgetError("받은 파일이 윈도우 프로그램이 아닙니다.")
    else:
        if signed_version(content) != version:
            raise WidgetError("받은 파일의 버전이 목록과 다릅니다.")
        try:
            compile(content, UPDATE_FILE, "exec")   # 문법만 확인합니다. 실행하지 않습니다.
        except SyntaxError as exc:
            raise WidgetError(f"받은 파일에 문법 오류가 있습니다: {exc}") from exc
    return version, content


def app_path() -> Path:
    """업데이트로 바꿀 파일: exe 로 실행 중이면 그 exe, 아니면 이 .py."""
    return Path(sys.executable).resolve() if FROZEN else Path(__file__).resolve()


script_path = app_path   # V12.6 까지의 이름


def backup_path() -> Path:
    """'업데이트할 때 이전 버전 남기기' 를 켰을 때만 생기는 이전 버전."""
    target = app_path()
    return target.with_name(target.name + ".bak")


def old_path() -> Path:
    """업데이트하는 동안만 잠깐 두는 이전 버전. 새 버전이 제대로 뜨면 지웁니다."""
    target = app_path()
    return target.with_name(target.name + ".old")


def install_update(content: bytes) -> None:
    """지금 파일을 .old 로 옮겨 두고 새 내용으로 바꿉니다.

    실행 중인 exe 는 지우거나 덮어쓸 수 없지만 이름은 바꿀 수 있어서 이렇게 합니다.
    """
    target, old = app_path(), old_path()
    staged = target.with_name(target.name + ".new")
    try:
        staged.write_bytes(content)
        old.unlink(missing_ok=True)
        os.replace(target, old)
        try:
            os.replace(staged, target)
        except OSError:
            os.replace(old, target)
            raise
    except OSError as exc:
        try:
            staged.unlink()
        except OSError:
            pass
        raise WidgetError(f"파일을 바꾸지 못했습니다. 폴더 쓰기 권한을 확인하거나, "
                          f"잠시 뒤 다시 해 주세요.\n{exc}") from exc


def restore_backup() -> bool:
    """업데이트를 취소합니다: .old 를 다시 지금 파일로 (새 버전은 이미 꺼져 있어야 합니다)."""
    try:
        os.replace(old_path(), app_path())
        return True
    except OSError as exc:
        log_error(f"이전 버전으로 되돌리지 못했습니다: {exc}")
        return False


def finish_update(keep_backup: bool) -> None:
    """새 버전이 뜬 뒤 남은 .old 를 지우거나(기본) .bak 로 남깁니다.

    이전 exe 가 완전히 꺼질 때까지는 지워지지 않으므로 잠시 다시 시도합니다.
    """
    old = old_path()
    deadline = time.time() + 90
    while old.exists() and time.time() < deadline:
        try:
            if keep_backup:
                os.replace(old, backup_path())
            else:
                old.unlink()
            return
        except OSError:
            time.sleep(1.5)
    if old.exists():
        log_error(f"이전 버전 파일을 지우지 못했습니다: {old}")


def swap_with_backup() -> bool:
    """지금 파일과 .bak 를 맞바꿉니다. 두 번 하면 원래대로 돌아옵니다."""
    script, backup = script_path(), backup_path()
    temp = script.with_name(script.name + ".swap")
    try:
        os.replace(script, temp)
        os.replace(backup, script)
        os.replace(temp, backup)
        return True
    except OSError as exc:
        log_error(f"이전 버전과 바꾸지 못했습니다: {exc}")
        if temp.exists() and not script.exists():
            os.replace(temp, script)
        return False


def launch_command() -> list:
    """이 위젯을 새로 띄우는 명령 (exe 또는 pythonw + .py)."""
    if FROZEN:
        return [str(app_path())]
    return [str(python_runner()), str(app_path())]


def launch_updated(marker: Path):
    """바뀐 파일로 위젯을 새로 띄웁니다. 새 위젯은 제대로 뜨면 marker 파일을 만듭니다."""
    env = dict(os.environ)
    env[UPDATE_MARKER_ENV] = str(marker)
    env.pop(UPDATE_TEST_ENV, None)
    if FROZEN:
        # exe 가 자기 자신을 띄울 때, 새 exe 가 이 exe 의 임시 폴더를 물려받지 않게 합니다.
        env["PYINSTALLER_RESET_ENVIRONMENT"] = "1"
    return subprocess.Popen(launch_command(), cwd=str(app_path().parent), env=env,
                            creationflags=CREATE_NO_WINDOW)


def report_started() -> None:
    """업데이트 뒤 새로 뜬 위젯이면, 제대로 떴다고 이전 위젯에 알립니다.

    이전 버전은 이 표시를 기다렸다가 없으면 되돌리므로, 다음 버전에서도 지우지 마세요.
    """
    marker = os.environ.pop(UPDATE_MARKER_ENV, None)
    if marker:
        try:
            Path(marker).write_text(str(os.getpid()), encoding="ascii")
        except OSError as exc:
            log_error(f"업데이트 시작 표시를 남기지 못했습니다: {exc}")


def manual_file():
    """이 버전의 설명서 PDF 경로. 없으면 None (그때는 download_manual 로 받습니다).

    exe 안의 설명서는 exe 가 꺼지면 사라지는 임시 폴더에 있어서, 설정 폴더로 복사해 엽니다.
    """
    local = app_path().parent / MANUAL_LOCAL.format(version=APP_VERSION)
    if local.is_file():
        return local
    cached = config_dir() / MANUAL_LOCAL.format(version=APP_VERSION)
    bundled = Path(getattr(sys, "_MEIPASS", "")) / MANUAL_RELEASE if FROZEN else None
    if bundled and bundled.is_file():
        try:
            if not cached.is_file() or cached.stat().st_size != bundled.stat().st_size:
                config_dir().mkdir(parents=True, exist_ok=True)
                shutil.copyfile(bundled, cached)
            return cached
        except OSError as exc:
            log_error(f"설명서를 꺼내지 못했습니다: {exc}")
    return cached if cached.is_file() else None


def download_manual() -> Path:
    """저장소의 최신 설명서를 서명된 목록과 대조해 받아 설정 폴더에 둡니다."""
    manifest = fetch_manifest()
    data = download_listed(manifest, MANUAL_RELEASE)
    target = config_dir() / MANUAL_LOCAL.format(version=manifest["version"])
    config_dir().mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return target


# ------------------------------------------------------------------ 자동 채팅
#
# 예정 시각은 모두 이 PC 의 현지 시각입니다.
#   interval : 매일 start 부터 every 시간마다 (그날 자정 전까지). 예) 07:00, 5 → 7·12·17·22시
#   times    : 매일 정해 둔 시각들.

def parse_hhmm(text):
    """'7:05' → (7, 5). 잘못된 값이면 None."""
    match = re.fullmatch(r"\s*(\d{1,2})\s*[:시]\s*(\d{1,2})?\s*분?\s*", str(text or ""))
    if not match:
        return None
    hour, minute = int(match.group(1)), int(match.group(2) or 0)
    return (hour, minute) if hour < 24 and minute < 60 else None


def format_hhmm(hour_minute) -> str:
    return f"{hour_minute[0]:02d}:{hour_minute[1]:02d}"


def clean_auto_chat(value) -> dict:
    """설정 파일의 자동 채팅 값을 검사해 빠지거나 잘못된 부분은 기본값으로 채웁니다."""
    cfg = dict(AUTO_CHAT_DEFAULT)
    if isinstance(value, dict):
        cfg.update({k: v for k, v in value.items() if k in AUTO_CHAT_DEFAULT})
    if cfg["mode"] not in ("off", "interval", "times"):
        cfg["mode"] = "off"
    start = parse_hhmm(cfg["start"])
    cfg["start"] = format_hhmm(start) if start else AUTO_CHAT_DEFAULT["start"]
    try:
        cfg["every"] = max(1, min(24, int(cfg["every"])))
    except (TypeError, ValueError):
        cfg["every"] = AUTO_CHAT_DEFAULT["every"]
    times = cfg["times"] if isinstance(cfg["times"], list) else []
    cfg["times"] = sorted({format_hhmm(t) for t in map(parse_hhmm, times) if t})
    cfg["skip_active"] = bool(cfg["skip_active"])
    cfg["message"] = clean_chat_message(cfg["message"])
    return cfg


def clean_chat_message(text) -> str:
    # 명령줄로 넘기므로 cmd 가 특별하게 해석하는 문자는 뺍니다.
    text = re.sub(r'["%^&|<>\r\n\t]', " ", str(text or "")).strip()[:60]
    return text or AUTO_CHAT_DEFAULT["message"]


def daily_chat_times(cfg) -> list:
    """하루 중 보낼 시각 목록 [(시, 분), ...]."""
    if cfg["mode"] == "interval":
        hour, minute = parse_hhmm(cfg["start"])
        return [(h, minute) for h in range(hour, 24, cfg["every"])]
    if cfg["mode"] == "times":
        return [parse_hhmm(t) for t in cfg["times"]]
    return []


def chat_slots(cfg, start, end) -> list:
    """start ~ end (현지 시각 datetime) 사이의 예정 시각들."""
    from datetime import timedelta
    times = daily_chat_times(cfg)
    slots = []
    day = start.replace(hour=0, minute=0, second=0, microsecond=0)
    while day <= end:
        slots.extend(day.replace(hour=h, minute=m) for h, m in times)
        day += timedelta(days=1)
    return sorted(slot for slot in slots if start <= slot <= end)


def due_chat_slot(cfg, now, last):
    """지금 보내야 할 예정 시각. 놓친 지 AUTO_CHAT_GRACE 를 넘었거나 이미 보냈으면 None."""
    from datetime import timedelta
    slots = chat_slots(cfg, now - timedelta(seconds=AUTO_CHAT_GRACE), now)
    slots = [slot for slot in slots if slot.timestamp() > last + 1]
    return slots[-1] if slots else None


def next_chat_slot(cfg, now):
    from datetime import timedelta
    slots = chat_slots(cfg, now + timedelta(seconds=1), now + timedelta(days=2))
    return slots[0] if slots else None


def five_hour_active(payload) -> bool:
    """5시간 창이 지금 진행 중인지 (리셋 시각이 1분 넘게 남았는지)."""
    for key, _label, _percent, reset in extract_gauges(payload):
        if key == "five_hour":
            return bool(reset and (reset - datetime.now(timezone.utc)).total_seconds() > 60)
    return False


def send_auto_chat(message) -> str:
    """Claude Code 로 짧은 메시지를 한 번 보내고 답을 돌려줍니다. 실패하면 WidgetError."""
    exe = claude_executable()
    if not exe:
        raise WidgetError("Claude Code 실행 파일을 찾지 못했습니다.")
    env = {k: v for k, v in os.environ.items() if k.upper() not in AUTO_CHAT_STRIP_ENV}
    lean = ["--tools", "", "--system-prompt", AUTO_CHAT_SYSTEM, "--no-session-persistence",
            "--strict-mcp-config", "--disable-slash-commands"]
    config_dir().mkdir(parents=True, exist_ok=True)
    for extra in (lean, []):     # 옛 Claude Code 가 모르는 옵션이면 기본 옵션만으로 다시
        args = ["-p", clean_chat_message(message), "--model", AUTO_CHAT_MODEL, *extra,
                "--output-format", "json"]
        try:
            proc = subprocess.run(cli_command(exe, *args), cwd=config_dir(), env=env,
                                  capture_output=True, stdin=subprocess.DEVNULL,
                                  timeout=AUTO_CHAT_TIMEOUT, creationflags=CREATE_NO_WINDOW)
        except subprocess.TimeoutExpired as exc:
            raise WidgetError("Claude Code 가 응답하지 않습니다.") from exc
        except OSError as exc:
            raise WidgetError(f"Claude Code 를 실행하지 못했습니다: {exc}") from exc
        out = proc.stdout.decode("utf-8", "replace").strip()
        err = proc.stderr.decode("utf-8", "replace").strip()
        if extra and proc.returncode != 0 and "unknown option" in (err + out).lower():
            continue
        try:
            result = json.loads(out.splitlines()[-1]) if out else {}
        except ValueError:
            result = {}
        if proc.returncode == 0 and isinstance(result, dict) and not result.get("is_error"):
            return str(result.get("result") or "").strip()[:40]
        detail = (result.get("result") if isinstance(result, dict) else None) or err or out
        raise WidgetError(f"보내지 못했습니다: {str(detail)[:200]}")
    raise WidgetError("보내지 못했습니다.")


# ------------------------------------------------------------------ 응답 해석

def parse_reset(value):
    if isinstance(value, (int, float)) and value > 0:
        seconds = value / 1000.0 if value > 1e11 else float(value)
        return datetime.fromtimestamp(seconds, timezone.utc)
    if isinstance(value, str) and value:
        text = value.strip().replace("Z", "+00:00")
        try:
            parsed = datetime.fromisoformat(text)
        except ValueError:
            return None
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)
    return None


def _percent(value):
    """0~1 비율과 0~100 퍼센트를 모두 받아 퍼센트로 정규화합니다."""
    number = float(value)
    if 0.0 < number <= 1.0 and not float(number).is_integer():
        number *= 100.0
    return max(0.0, min(100.0, number))


PERCENT_FIELDS = ("utilization", "percent", "used_percent", "percent_used",
                  "percentage", "usage_percent", "used", "usage")
RESET_FIELDS = ("resets_at", "reset_at", "resetsAt", "resets", "reset",
                "resets_at_utc", "expires_at")
NAME_FIELDS = ("key", "name", "id", "type", "model", "limit_type", "window", "label")


def _find_percent(node):
    # {"used": 120, "limit": 400} 형태를 먼저 확인합니다.
    # used 를 단독 퍼센트로 읽으면 120% 가 되어버리기 때문입니다.
    used = node.get("used")
    limit = node.get("limit") or node.get("total") or node.get("max")
    if (isinstance(used, (int, float)) and not isinstance(used, bool)
            and isinstance(limit, (int, float)) and not isinstance(limit, bool)
            and limit > 0):
        return used / limit * 100.0

    for field in PERCENT_FIELDS:
        value = node.get(field)
        if isinstance(value, bool):
            continue
        if isinstance(value, (int, float)):
            return value
    return None


def _find_reset(node):
    for field in RESET_FIELDS:
        reset = parse_reset(node.get(field))
        if reset:
            return reset
    return None


def _find_name(node):
    for field in NAME_FIELDS:
        value = node.get(field)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return None


KIND_LABELS = {
    "session": "5시간",
    "weekly_all": "7일",
    "weekly_scoped": "7일",
    "five_hour": "5시간",
}
# limits 배열의 kind 는 최상위 키와 같은 값을 중복해서 담고 있습니다.
KIND_ALIASES = {"session": "five_hour", "weekly_all": "seven_day"}

# 사용량 게이지가 아닌 항목들. 필요하면 config.json 의 hidden 에서 빼면 다시 보입니다.
SKIP_KEYS = {"spend", "extra_usage", "used", "limit"}


def parse_limits_array(payload) -> list:
    """limits 배열을 해석합니다.

    모델별(scoped) 한도가 여기에만 들어 있어서, 이 배열을 읽지 않으면
    Fable 같은 모델별 사용량을 놓치게 됩니다.
    """
    entries = payload.get("limits") if isinstance(payload, dict) else None
    if not isinstance(entries, list):
        return []

    gauges = []
    for index, item in enumerate(entries):
        if not isinstance(item, dict):
            continue
        raw = _find_percent(item)
        if raw is None:
            continue
        kind = str(item.get("kind") or "")

        scope = item.get("scope") if isinstance(item.get("scope"), dict) else {}
        model = scope.get("model") if isinstance(scope.get("model"), dict) else {}
        surface = scope.get("surface") if isinstance(scope.get("surface"), dict) else {}
        scope_name = (model.get("display_name") or model.get("id")
                      or surface.get("display_name") or surface.get("id"))

        if scope_name:
            key = f"scoped_{str(scope_name).lower().replace(' ', '_')}"
            window = KIND_LABELS.get(kind, "")
            label = f"{scope_name} {window}".strip()
        else:
            key = KIND_ALIASES.get(kind, kind or f"limits_{index}")
            label = LABELS.get(key, KIND_LABELS.get(kind, key.replace("_", " ")))

        gauges.append((key, label, _percent(raw), _find_reset(item)))
    return gauges


def extract_gauges(payload) -> list:
    """사용률을 가진 모든 항목을 찾아 (키, 라벨, 퍼센트, 리셋시각) 목록으로.

    limits 배열을 먼저 읽고(모델별 한도가 여기 있습니다), 그다음 나머지 구조를
    재귀적으로 훑어 빠진 항목을 채웁니다.
    """
    found = {}
    for key, label, percent, reset in parse_limits_array(payload):
        found.setdefault(key, (key, label, percent, reset))

    def walk(node, key, depth):
        if depth > 8:
            return
        if isinstance(node, list):
            for index, child in enumerate(node):
                if isinstance(child, dict):
                    inner = _find_name(child) or (f"{key}_{index}" if key else str(index))
                    walk(child, inner, depth + 1)
            return
        if not isinstance(node, dict):
            return

        raw = _find_percent(node)
        name = key or _find_name(node)
        if raw is not None and name and name not in found and name not in SKIP_KEYS:
            found[name] = (name, LABELS.get(name, name.replace("_", " ")),
                           _percent(raw), _find_reset(node))

        for child_key, child in node.items():
            if child_key in ("limits",) or child_key in SKIP_KEYS:
                continue          # limits 는 위에서 처리했고, 나머지는 게이지가 아닙니다.
            if isinstance(child, (dict, list)):
                walk(child, child_key, depth + 1)

    walk(payload, None, 0)

    def sort_key(item):
        try:
            return (0, PRIORITY.index(item[0]), "")
        except ValueError:
            return (1 if item[0].startswith("scoped_") else 2, 0, item[0])

    return sorted(found.values(), key=sort_key)


def format_remaining(reset) -> str:
    if not reset:
        return ""
    delta = (reset - datetime.now(timezone.utc)).total_seconds()
    if delta <= 0:
        return "리셋됨"
    hours, remainder = divmod(int(delta), 3600)
    minutes = remainder // 60
    if hours >= 24:
        return f"{hours // 24}일 {hours % 24}시간"
    if hours:
        return f"{hours}시간 {minutes}분"
    return f"{minutes}분"


FIVE_HOURS = 5 * 3600
SEVEN_DAYS = 7 * 86400


def window_seconds(key):
    if "five_hour" in key or key == "session":
        return FIVE_HOURS
    if "seven_day" in key or "weekly" in key or key.startswith("scoped_"):
        return SEVEN_DAYS
    return None


def pace_fraction(key, reset, now):
    length = window_seconds(key)
    if not length or not reset:
        return None
    elapsed = length - (reset - now).total_seconds()
    return max(0.0, min(1.0, elapsed / length))


def pace_caption(key, fraction):
    """기본 문구와, 리셋 안내 옆이 좁을 때 쓸 짧은 문구."""
    if window_seconds(key) == FIVE_HOURS:
        hours, minutes = divmod(int(round(fraction * FIVE_HOURS, 6)) // 60, 60)
        text = f"{hours}시간 {minutes}분" if hours else f"{minutes}분"
        return f"5시간 중 {text}", text
    day = min(7, int(fraction * 7) + 1)
    return f"7일 중 {day}일째", f"{day}일째"


def exhaustion_time(when, now):
    local = when.astimezone()
    days = (local.date() - now.astimezone().date()).days
    if days == 0:
        return f"{local:%H:%M}"
    if days == 1:
        return f"내일 {local:%H:%M}"
    weekday = "월화수목금토일"[local.weekday()]
    return f"{local.month}/{local.day}({weekday}) {local:%H:%M}"


def pace_verdict(gauges, fractions, now):
    """판정·색상·상세 안내. 리셋보다 늦게 소진되는 항목은 경고하지 않습니다."""
    soonest = None
    relaxed = True
    for (key, label, percent, reset), f in zip(gauges, fractions):
        if f is None:
            continue
        if percent >= 100:      # 이미 다 쓴 항목은 예상 대신 리셋 시각을 알려 줍니다.
            remaining = format_remaining(reset)
            return "한도에 도달했어요", "danger", (label, f" · {remaining} 후 리셋" if remaining else "")
        if percent > f * 100 + 5:
            relaxed = False
        if f >= 0.05 and percent >= 5 and percent / f >= 100:
            seconds = (100 - percent) * (f * window_seconds(key)) / percent
            when = now + timedelta(seconds=seconds)
            if when <= reset and (soonest is None or when < soonest[0]):
                soonest = when, label
    if soonest:
        when, label = soonest
        return "빠르게 쓰는 중", "warn", (label, f" · 이대로면 {exhaustion_time(when, now)} 소진 예상")
    if relaxed:
        return "순조로워요", "dim", None
    return "조금 빠른 편이에요", "fg", None


def compact_tokens(value):
    for scale, unit in ((10**9, "B"), (10**6, "M"), (1000, "K")):
        if value >= scale:
            return f"{value / scale:.1f}".rstrip("0").rstrip(".") + unit
    return str(value)


def bar_color(percent: float) -> str:
    if percent >= 85:
        return DANGER
    if percent >= 60:
        return WARN
    return OK


# ------------- 이 PC 세션별 사용량 (V12.8)
# Incremental, read-only local usage estimates. No API, credentials or disk cache.


class _UsageRecord(NamedTuple):
    when: _su_dt.datetime
    output: int
    sid: str
    input: int
    write: int
    read: int
    cost: Optional[float]  # None identifies a non-Claude response, even at zero tokens.


class _UsageFile(NamedTuple):
    identity: tuple
    size: int
    mtime: int
    offset: int  # first byte after the last complete line
    records: dict
    folders: dict
    titles: dict


class SessionUsageTracker:
    """Publish immutable snapshots so a UI read never waits for a multi-GB scan."""

    # USD per million input, output and cache-read tokens. The first rate in
    # each family is also its fallback; a major alone is not a wildcard.
    _rates = {
        'fable': {(5, 2): (8, 40, .20), (5, 1): (10, 50, 1), (5,): (10, 50, 1)},
        'opus': {(5, 5): (4, 20, .20), (5,): (5, 25, .50),
                 (4, 8): (5, 25, .50), (4, 7): (5, 25, .50), (4, 6): (5, 25, .50)},
        'sonnet': {(5, 5): (2, 10, .10), (5,): (2, 10, .20), (4, 6): (3, 15, .30)},
        'haiku': {(5, 5): (.10, .50, .01), (4, 5): (1, 5, .10)},
    }
    _keys = ('input_tokens', 'output_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens')

    def __init__(self, projects_dir=None, title_roots=None):
        home = os.environ.get('USERPROFILE') or os.path.expanduser('~')
        config = os.environ.get('CLAUDE_CONFIG_DIR') or os.path.join(home, '.claude')
        self._projects = os.fspath(projects_dir) if projects_dir is not None else os.path.join(config, 'projects')
        if isinstance(title_roots, (str, os.PathLike)):
            title_roots = [title_roots]
        self._roots = None if title_roots is None else tuple(map(os.fspath, title_roots))
        self._scan_lock = threading.Lock()
        self._lock = threading.Lock()
        self._files = {}
        self._meta = {}
        self._snapshot = (False, (), {}, 0, 0, 0.0)
        self.last_error = None

    @classmethod
    def _rate(cls, model):
        match = re.search(r'\b(fable|mythos|opus|sonnet|haiku)\b(?:[-. ](\d{1,2})\b(?:[-. ](\d{1,2})\b)?)?', model)
        if not match:
            return cls._rates['opus'][5, 5]
        family, major, minor = match.groups()
        rates = cls._rates['fable' if family == 'mythos' else family]
        version = tuple(int(x) for x in (major, minor) if x)
        return rates.get(version, next(iter(rates.values())))

    @staticmethod
    def _timestamp(value):
        if isinstance(value, str):
            try:
                if value.endswith('Z'):
                    value = value[:-1] + '+00:00'
                when = _su_dt.datetime.fromisoformat(value)
                if when.tzinfo is not None:
                    return when.astimezone(_su_dt.timezone.utc)
            except (ValueError, OverflowError):
                pass
        return None

    @staticmethod
    def _text(value):
        return value.strip() if isinstance(value, str) else ''

    @staticmethod
    def _keep(records, key, item):
        previous = records.get(key)
        if previous is None or item[:2] > previous[:2]:  # timestamp, then output
            records[key] = item

    @classmethod
    def _assistant(cls, row, sid, cutoff, records):
        msg = row.get('message')
        if not isinstance(msg, dict) or not isinstance(msg.get('usage'), dict):
            return
        mid = cls._text(msg.get('id'))
        key = ('msg', mid) if mid else ('req', cls._text(row.get('requestId')))
        model = cls._text(msg.get('model')).lower()
        when = cls._timestamp(row.get('timestamp'))
        if not key[1] or model == '<synthetic>' or when is None or when < cutoff:
            return
        usage = msg['usage']
        counts = tuple(usage.get(k, 0) for k in cls._keys)
        if not any(k in usage for k in cls._keys) or not all(type(n) is int and 0 <= n < 2**63 for n in counts):
            return
        inp, out, write, read = counts
        split = usage.get('cache_creation')
        hour = 0
        if isinstance(split, dict):
            short = split.get('ephemeral_5m_input_tokens', 0)
            long = split.get('ephemeral_1h_input_tokens', 0)
            if all(type(n) is int and 0 <= n < 2**63 for n in (short, long)):
                if 'cache_creation_input_tokens' not in usage:
                    write = short + long
                if long <= write:
                    hour = long
        cost = None
        if model.startswith('claude-'):
            price_in, price_out, price_read = cls._rate(model)
            # Unattributed writes, including older logs without a split, use 5m.
            cost = (price_in * (inp + 1.25 * (write - hour) + 2 * hour)
                    + price_out * out + price_read * read) / 1_000_000
        cls._keep(records, key, _UsageRecord(when, out, sid, inp, write, read, cost))

    @staticmethod
    def _is_link(entry):
        if entry.is_symlink():
            return True
        is_junction = getattr(entry, 'is_junction', None)
        if is_junction is not None:
            return is_junction()
        # Python 3.8~3.11에서도 Windows 정션을 따라가지 않습니다.
        return (os.name == 'nt' and
                bool(getattr(entry.stat(follow_symlinks=False), 'st_file_attributes', 0) & 0x400))

    @staticmethod
    def _paths(root, metadata=False):
        # Do not follow links or junctions out of a local log tree. Propagate
        # traversal errors rather than silently publishing a partial snapshot.
        pending = [root]
        while pending:
            with os.scandir(pending.pop()) as entries:
                for entry in entries:
                    if SessionUsageTracker._is_link(entry):
                        continue
                    if entry.is_dir():
                        pending.append(entry.path)
                    elif entry.is_file():
                        name = entry.name.lower()
                        if metadata:
                            if name.startswith('local_') and name.endswith('.json'):
                                yield entry.path
                        elif name.endswith('.jsonl'):
                            yield entry.path

    def _title_roots(self):
        if self._roots is not None:
            yield from self._roots
            return
        local = os.environ.get('LOCALAPPDATA')
        if local:
            parent = os.path.join(local, 'Claude-Data')
            if os.path.isdir(parent):
                with os.scandir(parent) as profiles:
                    for entry in profiles:
                        if not self._is_link(entry) and entry.is_dir():
                            yield os.path.join(entry.path, 'claude-code-sessions')
        roaming = os.environ.get('APPDATA')
        if roaming:
            yield os.path.join(roaming, 'Claude', 'claude-code-sessions')

    def _metadata(self):
        cache = {}
        for root in self._title_roots():
            if not os.path.isdir(root):
                continue
            for path in self._paths(root, metadata=True):
                mtime = os.stat(path).st_mtime_ns
                old = self._meta.get(path)
                if old and mtime == old[0]:
                    cache[path] = old
                    continue
                try:
                    with open(path, 'rb') as stream:
                        data = json.load(stream)
                except (ValueError, RecursionError):  # Desktop may be writing it
                    if old:
                        cache[path] = old
                    continue
                if isinstance(data, dict):
                    cache[path] = (mtime, self._text(data.get('cliSessionId')), self._text(data.get('title')))
        return cache

    @staticmethod
    def _identity(stat):
        return (stat.st_dev, stat.st_ino, getattr(stat, 'st_birthtime_ns', None))

    def _read_file(self, path, stat, cutoff):
        identity = self._identity(stat)
        size, mtime = stat.st_size, stat.st_mtime_ns
        old = self._files.get(path)
        if old and (identity != old.identity or size < old.size or
                    (size == old.size and mtime != old.mtime)):
            old = None
        if old and size == old.size:
            if all(r.when >= cutoff for r in old.records.values()):
                return old
            return old._replace(records={k: r for k, r in old.records.items() if r.when >= cutoff})

        offset = old.offset if old else 0
        records = {k: r for k, r in old.records.items() if r.when >= cutoff} if old else {}
        titles = old.titles.copy() if old else {}
        folders = old.folders.copy() if old else {}
        with open(path, 'rb', buffering=1024 * 1024) as stream:
            if self._identity(os.fstat(stream.fileno())) != identity:
                raise OSError('log replaced during scan')
            stream.seek(offset)
            while offset < size:
                raw = stream.readline(size - offset)
                if not raw.endswith(b'\n'):
                    if offset + len(raw) < size:
                        raise OSError('log truncated during scan')
                    break  # do not commit the tail, even if it is valid JSON
                offset += len(raw)
                # As in the probe, prefilter bytes, then verify the TOP-LEVEL
                # type. Never inspect message content or retain transcript rows.
                if (b'"assistant"' not in raw and b'"summary"' not in raw
                        and b'"custom' not in raw
                        and (folders or b'"cwd"' not in raw)):
                    continue
                try:
                    row = json.loads(raw)
                except (ValueError, RecursionError):
                    continue
                if not isinstance(row, dict):
                    continue
                sid = self._text(row.get('sessionId'))
                cwd = self._text(row.get('cwd'))
                if cwd:
                    folder = ntpath.basename(ntpath.normpath(cwd))
                    if folder:
                        folders.setdefault(sid, folder)
                kind = row.get('type')
                if kind == 'assistant' and sid:
                    self._assistant(row, sid, cutoff, records)
                elif kind in ('summary', 'custom-title', 'customTitle'):
                    title = self._text(row.get('summary') if kind == 'summary' else
                                       row.get('customTitle') or row.get('title'))
                    if title:
                        when = self._timestamp(row.get('timestamp'))
                        rank = (when.timestamp() if when else stat.st_mtime, offset)
                        if rank >= titles.get(sid, ((), ''))[0]:
                            titles[sid] = (rank, title)
        return _UsageFile(identity, size, mtime, offset, records, folders, titles)

    def _scan(self, started):
        cutoff = _su_dt.datetime.now(_su_dt.timezone.utc) - _su_dt.timedelta(days=8)
        threshold = cutoff.timestamp()
        files, best, titles, folders = {}, {}, {}, {}
        if self._files or os.path.isdir(self._projects):
            for path in sorted(self._paths(self._projects), key=lambda p: (p.count(os.sep), p)):
                # DirEntry.stat() returns zero inode numbers on Windows.
                stat = os.stat(path)
                if stat.st_mtime < threshold and path not in self._files:
                    continue
                state = self._read_file(path, stat, cutoff)
                if stat.st_mtime < threshold and not state.records:
                    continue
                files[path] = state
                # Per-file winners allow truncation/deletion to uncover a prior
                # copy elsewhere. No need to reread any of those other files.
                for key, record in state.records.items():
                    self._keep(best, key, record)
                # Summary and cwd lines can lack sessionId. Prefer the sole
                # actual session in the file, even when the log was renamed.
                owner = ''
                if '' in state.titles or '' in state.folders:
                    ids = {r.sid for r in state.records.values()}
                    parts = os.path.normpath(path).split(os.sep)
                    if len(ids) == 1:
                        owner = next(iter(ids))
                    elif 'subagents' in parts:
                        owner = parts[parts.index('subagents') - 1]
                    else:
                        owner = os.path.splitext(parts[-1])[0]
                for sid, folder in state.folders.items():
                    folders.setdefault(sid or owner, folder)
                for sid, candidate in state.titles.items():
                    sid = sid or owner
                    if sid not in titles or candidate[0] > titles[sid][0]:
                        titles[sid] = candidate
        names = {sid: f'{folder} · {sid[:8]}' for sid, folder in folders.items()}
        names.update({sid: value[1] for sid, value in titles.items()})
        meta = self._metadata()
        for _, sid, title in sorted(meta.values()):
            if sid and title:
                names[sid] = ' '.join(title.split())
        snapshot = (True, tuple(best.values()), names, len(files),
                    sum(f.size for f in files.values()), time.perf_counter() - started)
        with self._lock:
            self._files, self._meta, self._snapshot = files, meta, snapshot

    def refresh(self) -> None:
        """Serialize scans; an I/O failure leaves all published state and cursors intact."""
        with self._scan_lock:
            try:
                self._scan(time.perf_counter())
            except Exception:
                self.last_error = traceback.format_exc()
            else:
                self.last_error = None

    def summary(self, start, end, include_other=False, limit=None) -> dict:
        """Inclusive aware window. files/bytes describe indexed logs, not the latest delta."""
        with self._lock:
            ready, records, names, count, size, elapsed = self._snapshot
        sessions, other_ids = {}, set()
        other_tokens = 0
        for item in records:
            if not start <= item.when <= end:
                continue
            sid = item.sid
            tokens = item.input + item.output + item.write + item.read
            if item.cost is None:
                other_ids.add(sid)
                other_tokens += tokens
                if not include_other:
                    continue
            if sid not in sessions:
                sessions[sid] = dict(id=sid, title=names.get(sid, sid[:8]), cost=0.0, share=0.0,
                                     tokens=0, input=0, output=0, cache_write=0, cache_read=0,
                                     other_tokens=0, last=item.when)
            row = sessions[sid]
            row['last'] = max(row['last'], item.when)
            if item.cost is None:
                row['other_tokens'] += tokens
            else:
                row['cost'] += item.cost
                row['tokens'] += tokens
                row['input'] += item.input
                row['output'] += item.output
                row['cache_write'] += item.write
                row['cache_read'] += item.read
        ordered = sorted(sessions.values(), key=lambda r: (-r['cost'], -r['other_tokens'], r['id']))
        total = sum((r['cost'] for r in ordered), 0.0)
        if total:
            for row in ordered:
                row['share'] = row['cost'] / total
        return dict(ready=ready, sessions=ordered[:limit], total_cost=total,
                    total_tokens=sum(r['tokens'] for r in ordered),
                    other=dict(sessions=len(other_ids), tokens=other_tokens),
                    files=count, bytes=size, scan_seconds=elapsed)


# --------------------------------------------------------------------- 디자인

SUPERSAMPLE = 4            # 도형을 4배로 그린 뒤 줄여 테두리를 매끄럽게 합니다.
MIN_SCALE, MAX_SCALE = 0.6, 2.5
SIZE_PRESETS = (70, 85, 100, 120, 150, 200)
OPACITY_PRESETS = ((100, "불투명"), (90, "90%"), (75, "75%"), (50, "50%"), (25, "25%"),
                   (0, "완전 투명 (글자·막대만)"))
# 배경을 투명하게 했을 때 글자를 어떻게 보일지.
CLEAR_TEXT_MODES = {
    "black": "검정 글씨 (밝은 바탕화면용)",
    "white": "흰 글씨 + 그림자 (어두운 바탕화면용)",
    "original": "원래 색 + 번짐 (V12.1 방식)",
}
CARD_SIZE_PRESETS = (70, 85, 100, 120, 150, 200)
HOVER_POLL_MS = 40
HOVER_OPEN_DELAY = 0.15    # 초. 원 가까이 이만큼 머물면 상세 카드를 엽니다.
HOVER_CLOSE_DELAY = 0.08   # 초. 링과 카드 사이 틈을 지날 때 깜빡이지 않을 만큼만 기다립니다.
RING_WARN, RING_DANGER = 75, 90
OVER_HUE_GAP = 20          # 넘친 부분 색이 막대 색과 이만큼(도) 다르지 않으면 다른 경고색을 씁니다.

# 모양. 값은 크기 100%, 화면 배율 100% 기준 픽셀입니다.
LAYOUTS = {
    "classic": {"name": "클래식 (목록)"},
    "ring": {"name": "링", "diameter": 120, "thickness": 9, "rings": 1,
             "sweep": 360, "caps": "round", "segments": 0},
    "orbit": {"name": "듀얼 링 (바깥·안쪽 두 항목)", "diameter": 136, "thickness": 8, "gap": 5,
              "rings": 2, "sweep": 360, "caps": "round", "segments": 0},
    "porcelain": {"name": "다이얼 (아래가 열린 링)", "diameter": 124, "thickness": 10, "rings": 1,
                  "sweep": 300, "caps": "round", "segments": 0},
    "segments": {"name": "세그먼트", "diameter": 128, "thickness": 7, "rings": 1,
                 "sweep": 360, "caps": "flat", "segments": 24},
}

# 색상. halo 는 배경을 투명하게 했을 때 글자 뒤에 까는 은은한 번짐 색입니다.
PALETTES = {
    "dark": {"name": "기본 다크", "bg": "#12141A", "line": "#2B3040", "track": "#262B38",
             "fg": "#E7E9EE", "dim": "#8A93A5", "accent": "#5FD68A", "accent2": "#78B8FF",
             "warn": "#F0C05A", "danger": "#F0705A", "halo": "#000000"},
    "claude": {"name": "Claude 아이보리", "bg": "#FAF9F5", "line": "#E5E2D8", "track": "#EDEAE0",
               "fg": "#141413", "dim": "#73726C", "accent": "#D97757", "accent2": "#6A9BCC",
               "warn": "#D9A23F", "danger": "#C4553F", "halo": "#FFFFFF"},
    "lavender": {"name": "파스텔 라벤더", "bg": "#F8F5FE", "line": "#E6DEF6", "track": "#ECE6F8",
                 "fg": "#2E2A42", "dim": "#7D7696", "accent": "#A98BEA", "accent2": "#F0A6C4",
                 "warn": "#E8B05A", "danger": "#E07A7A", "halo": "#FFFFFF"},
    "mint": {"name": "파스텔 민트", "bg": "#F2FAF6", "line": "#D6EEE3", "track": "#DFF1E9",
             "fg": "#1E3A32", "dim": "#6A887E", "accent": "#5CC7A0", "accent2": "#82B7E6",
             "warn": "#E8B05A", "danger": "#E07A7A", "halo": "#FFFFFF"},
    "peach": {"name": "파스텔 피치", "bg": "#FFF7F2", "line": "#F4DED2", "track": "#F7E6DC",
              "fg": "#43302A", "dim": "#94786D", "accent": "#F09C7B", "accent2": "#B7A2E2",
              "warn": "#E8AE4F", "danger": "#DF6B66", "halo": "#FFFFFF"},
    "sky": {"name": "파스텔 스카이", "bg": "#F3F8FE", "line": "#DAE8F7", "track": "#E2EDF8",
            "fg": "#1E3146", "dim": "#6B8096", "accent": "#6DADE8", "accent2": "#F2B48C",
            "warn": "#E8AE4F", "danger": "#E07070", "halo": "#FFFFFF"},
}

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageTk
except ImportError:        # main() 에서 설치 방법을 안내합니다.
    Image = None

FONT_FILES = {
    "regular": ("malgun.ttf",),
    "bold": ("malgunbd.ttf", "malgun.ttf"),
    "number": ("seguisb.ttf", "segoeuib.ttf", "malgunbd.ttf"),
}
_fonts = {}


def get_font(kind, size):
    key = (kind, size)
    if key not in _fonts:
        folder = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
        font = None
        for name in FONT_FILES[kind]:
            try:
                font = ImageFont.truetype(str(folder / name), size)
                break
            except OSError:
                continue
        _fonts[key] = font or ImageFont.load_default(size)
    return _fonts[key]


def rgb(color):
    return tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))


def mix(color, target, amount):
    """color 를 target 쪽으로 amount(0~1) 만큼 섞은 색."""
    amount = max(0.0, min(1.0, amount))
    return "#" + "".join(f"{round(a + (b - a) * amount):02X}"
                         for a, b in zip(rgb(color), rgb(target)))


def gauge_color(palette, percent, index=0):
    if percent >= RING_DANGER:
        return palette["danger"]
    if percent >= RING_WARN:
        return palette["warn"]
    return palette["accent2"] if index else palette["accent"]


def hue_gap(a, b):
    """두 색의 색상환 각도 차이(0~180도)."""
    def hue(color):
        return colorsys.rgb_to_hsv(*(v / 255 for v in rgb(color)))[0] * 360
    gap = abs(hue(a) - hue(b)) % 360
    return min(gap, 360 - gap)


def over_color(palette, color):
    """예상보다 많이 쓴 부분의 색. 붉은 경고색을 쓰고, 막대 색과 비슷하면 노란 경고색을 씁니다."""
    danger, warn = palette["danger"], palette["warn"]
    if color != danger and hue_gap(color, danger) >= OVER_HUE_GAP:
        return danger
    return warn


def ring_start(sweep):
    return -90 if sweep >= 360 else 90 + (360 - sweep) / 2


def ring_parts(sweep, caps, segments, fraction):
    """링을 이루는 호 목록: (시작, 각도, 채워졌는지, 끝을 둥글게 할지).

    각도는 3시 방향이 0도이고 시계 방향으로 늘어납니다.
    """
    start = ring_start(sweep)
    if segments:
        step = sweep / segments
        gap = min(step * 0.35, 4)
        lit = round(fraction * segments)
        return [(start + i * step + gap / 2, step - gap, i < lit, False)
                for i in range(segments)]
    round_caps = caps == "round"
    parts = [(start, sweep, False, round_caps and sweep < 360)]
    if fraction > 0:
        parts.append((start, sweep * min(1.0, fraction), True, round_caps))
    return parts


def wrap_text(text, font, width):
    """글자 단위로 줄을 나눕니다. 공백이 있으면 공백에서 끊습니다."""
    lines = []
    for paragraph in text.split("\n"):
        line = ""
        for char in paragraph:
            if line and font.getlength(line + char) > width:
                if " " in line.strip():
                    head, _, tail = line.rstrip().rpartition(" ")
                    lines.append(head)
                    line = tail + char
                else:
                    lines.append(line)
                    line = char.lstrip()
            else:
                line += char
        lines.append(line)
    return lines


def ellipsize(text, font, width):
    """현재 글꼴의 실제 너비를 재서 제목 끝을 줄입니다."""
    text = " ".join(text.split())
    if font.getlength(text) <= width:
        return text
    low, high = 0, len(text)
    while low < high:
        mid = (low + high + 1) // 2
        if font.getlength(text[:mid] + "…") <= width:
            low = mid
        else:
            high = mid - 1
    return text[:low].rstrip() + "…"


class Painter:
    """위젯 한 장면. 그릴 것을 목록으로 모아 두었다가 바뀌었을 때만 실제로 그립니다.

    도형은 4배로 그려 줄이고(매끄러운 테두리), 글자는 원래 크기로 얹습니다.
    배경 투명도(bg_alpha)는 카드·원판에만 적용되고 글자·막대·링은 불투명하게 남습니다.
    """

    def __init__(self, palette, bg_alpha, shadow=0, clear_text="black", outline=False):
        self.palette = palette
        self.bg_alpha = bg_alpha
        self.shadow = shadow       # 그림자 번짐 크기(px). 0 이면 그리지 않습니다.
        self.clear_text = clear_text if clear_text in CLEAR_TEXT_MODES else "black"
        self.outline = bool(outline)   # 투명할 때 글자에 또렷한 테두리(검정 글씨엔 흰색)
        self.ops = []

    def card(self, x0, y0, x1, y1, radius):
        self.ops.append(("card", x0, y0, x1, y1, radius))

    def disc(self, cx, cy, radius):
        self.ops.append(("disc", cx, cy, radius))

    @staticmethod
    def _pace_position(f, length):
        # 1초마다 장면을 비교하므로, 실제 그리는 해상도보다 작은 변화는 무시합니다.
        steps = max(1, round(length * SUPERSAMPLE))
        return round(f * steps) / steps if f is not None else None

    def bar(self, x0, y0, x1, y1, fraction, color, style="off", pace=None):
        f = self._pace_position(pace, x1 - x0)
        op = ("bar", x0, y0, x1, y1, fraction, color)
        # 연한 영역: 덜 썼으면 예상 위치까지 연하게, 더 썼으면 넘친 부분만 다른 색으로 그립니다.
        self.ops.append(op + (f,) if style == "shade" and f is not None and f != fraction else op)
        if style == "line" and f is not None:
            self._tick(x0 + (x1 - x0) * f, (y0 + y1) / 2, 0, 1, y1 - y0)

    def ring(self, cx, cy, r_mid, thickness, fraction, color, layout, style="off", pace=None):
        sweep = layout.get("sweep", 360)
        f = self._pace_position(pace, r_mid * math.radians(sweep))
        op = ("ring", cx, cy, r_mid, thickness, fraction, color,
              sweep, layout.get("caps"), layout.get("segments", 0))
        self.ops.append(op + (f,) if style == "shade" and f is not None and f != fraction else op)
        if style == "line" and f is not None:
            angle = math.radians(ring_start(sweep) + sweep * f)
            dx, dy = math.cos(angle), math.sin(angle)
            self._tick(cx + r_mid * dx, cy + r_mid * dy, dx, dy, thickness)

    def _tick(self, x, y, dx, dy, thickness):
        reach = thickness * 0.75
        self.ops.append(("tick", x - reach * dx, y - reach * dy, x + reach * dx, y + reach * dy,
                         max(1.5, thickness * 0.23)))

    def chevron(self, cx, cy, span, up):
        self.ops.append(("chevron", cx, cy, span, up))

    def dot(self, cx, cy, radius, color):
        self.ops.append(("dot", cx, cy, radius, color))

    def text(self, x, y, text, kind, size, color, anchor="la"):
        self.ops.append(("text", x, y, text, kind, size, color, anchor))

    @staticmethod
    def measure(text, kind, size):
        return get_font(kind, size).getlength(text)

    def render(self, width, height):
        palette, k = self.palette, SUPERSAMPLE
        # 0 이면 그 픽셀은 클릭이 통과해 위젯을 잡을 수 없으므로 최소 1 을 둡니다.
        back = max(1, round(255 * self.bg_alpha))
        image = Image.new("RGBA", (width, height), (0, 0, 0, 0))

        if self.shadow and self.bg_alpha > 0.05:
            mask = Image.new("L", (width, height), 0)
            draw = ImageDraw.Draw(mask)
            drop = self.shadow / 3
            for op in self.ops:
                if op[0] == "card":
                    _, x0, y0, x1, y1, radius = op
                    draw.rounded_rectangle([x0, y0 + drop, x1, y1 + drop], radius=radius, fill=255)
                elif op[0] == "disc":
                    _, cx, cy, radius = op
                    draw.ellipse([cx - radius, cy - radius + drop, cx + radius, cy + radius + drop], fill=255)
            strength = 0.18 * self.bg_alpha
            mask = mask.filter(ImageFilter.GaussianBlur(self.shadow)).point(lambda v: round(v * strength))
            image.putalpha(mask)                    # 검은 그림자

        shapes = Image.new("RGBA", (width * k, height * k), (0, 0, 0, 0))
        draw = ImageDraw.Draw(shapes)

        def box(cx, cy, radius):
            return [(cx - radius) * k, (cy - radius) * k, (cx + radius) * k, (cy + radius) * k]

        # 배경이 옅어진 정도(0 = 불투명 배경, 1 = 거의 투명).
        clear = max(0.0, min(1.0, (0.85 - self.bg_alpha) / 0.6))
        for op in self.ops:
            kind = op[0]
            if kind == "card":
                _, x0, y0, x1, y1, radius = op
                draw.rounded_rectangle([x0 * k, y0 * k, x1 * k - 1, y1 * k - 1], radius=radius * k,
                                       fill=rgb(palette["bg"]) + (back,),
                                       outline=rgb(palette["line"]) + (back,), width=k)
            elif kind == "disc":
                _, cx, cy, radius = op
                draw.ellipse(box(cx, cy, radius), fill=rgb(palette["bg"]) + (back,),
                             outline=rgb(palette["line"]) + (back,), width=k)
            elif kind == "bar":
                _, x0, y0, x1, y1, fraction, color, *shade = op
                radius = (y1 - y0) * k / 2
                draw.rounded_rectangle([x0 * k, y0 * k, x1 * k, y1 * k], radius=radius,
                                       fill=rgb(palette["track"]) + (255,))
                layers = [(fraction, color)]
                if shade and shade[0] > fraction:
                    layers.insert(0, (shade[0], mix(color, palette["track"], 0.62)))
                elif shade:
                    # 넘친 부분 색으로 끝까지 칠한 뒤, 예상 위치까지 원래 색을 덮습니다.
                    layers = [(fraction, over_color(palette, color)), (shade[0], color)]
                for amount, ink in layers:
                    if amount <= 0:
                        continue
                    right = x0 + max(y1 - y0, (x1 - x0) * min(1.0, amount))
                    draw.rounded_rectangle([x0 * k, y0 * k, right * k, y1 * k], radius=radius,
                                           fill=rgb(ink) + (255,))
            elif kind == "tick":
                _, x0, y0, x1, y1, weight = op
                points = (x0 * k, y0 * k, x1 * k, y1 * k)
                # 투명 배경과 밝은 채움 위에서도 보이도록 반대 명도의 가는 테두리를 둡니다.
                draw.line(points, fill=rgb(palette["halo"]), width=round(weight * 1.9 * k))
                draw.line(points, fill=rgb(palette["fg"]), width=round(weight * k))
            elif kind == "ring":
                _, cx, cy, r_mid, thickness, fraction, color, sweep, caps, segments, *shade = op
                outer = box(cx, cy, r_mid + thickness / 2)   # PIL 은 선을 상자 안쪽으로 그립니다.
                line = max(1, round(thickness * k))
                parts = ring_parts(sweep, caps, segments, fraction)
                inks = [color if part[2] else palette["track"] for part in parts]
                if shade and shade[0] < fraction:
                    over = over_color(palette, color)
                    if segments:
                        for i in range(round(shade[0] * segments), len(parts)):
                            if parts[i][2]:
                                inks[i] = over
                    else:
                        inks[-1] = over
                        if shade[0] > 0:
                            parts.append((ring_start(sweep), sweep * shade[0], True, caps == "round"))
                            inks.append(color)
                elif shade:
                    tint = mix(color, palette["track"], 0.62)
                    if segments:
                        for i in range(round(shade[0] * segments)):
                            if not parts[i][2]:
                                inks[i] = tint
                    else:
                        parts.insert(1, (ring_start(sweep), sweep * shade[0], False, caps == "round"))
                        inks.insert(1, tint)
                for (start, extent, _, round_ends), ink in zip(parts, inks):
                    fill = rgb(ink) + (255,)
                    if extent >= 360:
                        draw.ellipse(outer, outline=fill, width=line)
                    else:
                        draw.arc(outer, start, start + extent, fill=fill, width=line)
                    if round_ends:
                        for angle in (start, start + extent):
                            rad = math.radians(angle)
                            draw.ellipse(box(cx + r_mid * math.cos(rad), cy + r_mid * math.sin(rad),
                                             thickness / 2), fill=fill)
            elif kind == "chevron":
                _, cx, cy, span, up = op
                dx = span / 2
                dy = span / 4 * (-1 if up else 1)
                points = [((cx - dx) * k, (cy - dy) * k), (cx * k, (cy + dy) * k),
                          ((cx + dx) * k, (cy - dy) * k)]
                weight = max(1.5, span * 0.19)
                ink = self.clear_style(clear, "bold", palette["fg"])[1]
                if self.outline and clear > 0:
                    draw.line(points, fill=self.outline_color(), width=round(weight * 2.25 * k), joint="curve")
                draw.line(points, fill=ink, width=round(weight * k), joint="curve")
            elif kind == "dot":
                _, cx, cy, radius, color = op
                draw.ellipse(box(cx, cy, radius), fill=rgb(color) + (255,))

        # 미리 곱한 알파(RGBa)로 줄여야 반투명 가장자리에 검은 테가 생기지 않습니다.
        image.alpha_composite(shapes.convert("RGBa").reduce(k).convert("RGBA"))

        for op in self.ops:
            if op[0] == "text":
                self._text(image, clear, *op[1:])
        return image

    def clear_style(self, clear, kind, color):
        """배경이 투명할 때 글자의 (굵기, 색, 번짐 세기, 번짐 색)."""
        mode, palette = self.clear_text, self.palette
        if clear <= 0:
            return kind, color, 0.0, palette["halo"]
        if mode == "original":       # V12.1 방식: 원래 색 + 바탕색 번짐
            return kind, color, clear, palette["halo"]
        if clear >= 0.5 and kind == "regular":
            kind = "bold"            # 배경 없이 떠 있을 때는 굵게 해야 또렷합니다.
        dim = color == palette["dim"]
        if mode == "black":
            if color in (palette["warn"], palette["danger"]):
                target, amount = "#000000", 0.35 * clear   # 경고색은 살리되 더 진하게
            else:
                target, amount = ("#333333" if dim else "#000000"), clear
            return kind, mix(color, target, amount), 0.0, "#000000"
        # white: 흰 글씨 + 은은한 검은 그림자 (어두운 바탕화면용)
        if color in (palette["warn"], palette["danger"]):
            return kind, color, clear * 0.7, "#000000"
        target = "#D6D6D6" if dim else "#FFFFFF"
        return kind, mix(color, target, clear), clear * 0.7, "#000000"

    def outline_color(self):
        return {"black": "#FFFFFF", "white": "#000000"}.get(self.clear_text, self.palette["halo"])

    def _text(self, image, clear, x, y, text, kind, size, color, anchor):
        kind, color, halo, halo_color = self.clear_style(clear, kind, color)
        font = get_font(kind, size)
        left, top, right, bottom = font.getbbox(text, anchor=anchor)
        pad = 6
        width, height = int(right - left) + 2 * pad, int(bottom - top) + 2 * pad
        if width <= 2 * pad or height <= 2 * pad:
            return
        mask = Image.new("L", (width, height), 0)
        ImageDraw.Draw(mask).text((pad - left, pad - top), text, font=font, fill=255, anchor=anchor)
        ox, oy = round(x + left - pad), round(y + top - pad)
        layers = []
        if self.outline and clear > 0:   # 또렷한 테두리. 번짐 대신 씁니다.
            stroke = max(1, min(pad - 1, round(size * 0.11)))
            edge = Image.new("L", (width, height), 0)
            ImageDraw.Draw(edge).text((pad - left, pad - top), text, font=font, fill=255,
                                      anchor=anchor, stroke_width=stroke, stroke_fill=255)
            layers.append((edge.point(lambda v: round(v * min(1.0, clear * 2))), self.outline_color()))
        elif halo > 0:   # 배경이 옅을수록 글자 뒤에 은은한 번짐을 깔아 어떤 바탕화면에서도 읽히게
            glow = mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2.6))
            layers.append((glow.point(lambda v: min(255, round(v * 1.6 * halo))), halo_color))
        layers.append((mask, color))
        for alpha, fill in layers:
            layer = Image.new("RGBA", (width, height), rgb(fill) + (0,))
            layer.putalpha(alpha)
            crop_x, crop_y = max(0, -ox), max(0, -oy)
            if crop_x or crop_y:
                layer = layer.crop((crop_x, crop_y, width, height))
            image.alpha_composite(layer, dest=(ox + crop_x, oy + crop_y))


# ----------------------------------------------------------- 윈도우 화면 처리

def enable_dpi_awareness():
    """화면 배율(125%, 150% 등)에서 윈도우가 위젯을 늘려 흐리게 만들지 않도록 합니다."""
    if os.name != "nt":
        return
    import ctypes
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)     # 모니터마다 배율이 달라도 선명하게
    except (AttributeError, OSError):
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except (AttributeError, OSError):
            pass


def _monitor(x, y, nearest=True):
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    user32.MonitorFromPoint.restype = wintypes.HMONITOR
    user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
    return user32.MonitorFromPoint(wintypes.POINT(int(x), int(y)), 2 if nearest else 0)


def point_on_screen(x, y) -> bool:
    if os.name != "nt":
        return True
    try:
        return bool(_monitor(x, y, nearest=False))
    except (OSError, AttributeError, ValueError):
        return True


def monitor_at(x, y):
    """점 (x, y) 가 있는 모니터의 (작업 영역, 화면 배율). 모르면 (None, 1.0)."""
    if os.name != "nt":
        return None, 1.0
    try:
        import ctypes
        from ctypes import wintypes

        class MonitorInfo(ctypes.Structure):
            _fields_ = [("cbSize", wintypes.DWORD), ("rcMonitor", wintypes.RECT),
                        ("rcWork", wintypes.RECT), ("dwFlags", wintypes.DWORD)]

        monitor = _monitor(x, y)
        user32 = ctypes.windll.user32
        user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MonitorInfo)]
        info = MonitorInfo()
        info.cbSize = ctypes.sizeof(MonitorInfo)
        area = None
        if user32.GetMonitorInfoW(monitor, ctypes.byref(info)):
            rect = info.rcWork
            area = (rect.left, rect.top, rect.right, rect.bottom)
        factor = 1.0
        try:
            dpi_x, dpi_y = ctypes.c_uint(), ctypes.c_uint()
            if ctypes.windll.shcore.GetDpiForMonitor(monitor, 0, ctypes.byref(dpi_x),
                                                     ctypes.byref(dpi_y)) == 0:
                factor = dpi_x.value / 96.0
        except (AttributeError, OSError):
            pass
        return area, factor
    except (OSError, AttributeError, ValueError):
        return None, 1.0


class LayeredWindow:
    """창 전체를 픽셀마다 다른 투명도로 그립니다 (UpdateLayeredWindow).

    예전 방식(-transparentcolor)은 '이 색이면 뚫기' 라서 원의 가장자리가 계단처럼
    울퉁불퉁했습니다. 이 방식은 가장자리 픽셀이 반투명하게 섞여 매끄럽고,
    배경만 투명하게 하고 글자는 불투명하게 남기는 것도 가능합니다.
    """

    def __init__(self, root):
        import ctypes
        from ctypes import wintypes

        class BitmapInfoHeader(ctypes.Structure):
            _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG),
                        ("biHeight", wintypes.LONG), ("biPlanes", wintypes.WORD),
                        ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                        ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG),
                        ("biYPelsPerMeter", wintypes.LONG), ("biClrUsed", wintypes.DWORD),
                        ("biClrImportant", wintypes.DWORD)]

        class BlendFunction(ctypes.Structure):
            _fields_ = [("BlendOp", ctypes.c_ubyte), ("BlendFlags", ctypes.c_ubyte),
                        ("SourceConstantAlpha", ctypes.c_ubyte), ("AlphaFormat", ctypes.c_ubyte)]

        self.ctypes, self.wintypes = ctypes, wintypes
        self.BitmapInfoHeader, self.BlendFunction = BitmapInfoHeader, BlendFunction
        user32, gdi32 = ctypes.windll.user32, ctypes.windll.gdi32
        self.user32, self.gdi32 = user32, gdi32

        user32.GetAncestor.restype = wintypes.HWND
        user32.GetAncestor.argtypes = [wintypes.HWND, wintypes.UINT]
        user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
        user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
        user32.GetDC.restype = wintypes.HDC
        user32.GetDC.argtypes = [wintypes.HWND]
        user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
        user32.UpdateLayeredWindow.argtypes = [
            wintypes.HWND, wintypes.HDC, ctypes.POINTER(wintypes.POINT),
            ctypes.POINTER(wintypes.SIZE), wintypes.HDC, ctypes.POINTER(wintypes.POINT),
            wintypes.DWORD, ctypes.POINTER(BlendFunction), wintypes.DWORD]
        gdi32.CreateCompatibleDC.restype = wintypes.HDC
        gdi32.CreateCompatibleDC.argtypes = [wintypes.HDC]
        gdi32.CreateDIBSection.restype = wintypes.HBITMAP
        gdi32.CreateDIBSection.argtypes = [wintypes.HDC, ctypes.c_void_p, wintypes.UINT,
                                           ctypes.POINTER(ctypes.c_void_p), wintypes.HANDLE,
                                           wintypes.DWORD]
        gdi32.SelectObject.restype = wintypes.HGDIOBJ
        gdi32.SelectObject.argtypes = [wintypes.HDC, wintypes.HGDIOBJ]
        gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
        gdi32.DeleteDC.argtypes = [wintypes.HDC]

        root.update_idletasks()
        self.hwnd = user32.GetAncestor(root.winfo_id(), 2)       # 최상위 창
        if not self.hwnd:
            raise OSError("창 핸들을 얻지 못했습니다.")
        style = user32.GetWindowLongW(self.hwnd, -20)             # GWL_EXSTYLE
        user32.SetWindowLongW(self.hwnd, -20, style | 0x00080000)  # WS_EX_LAYERED

    def show(self, image, x, y):
        ctypes, wintypes = self.ctypes, self.wintypes
        width, height = image.size
        red, green, blue, alpha = image.convert("RGBa").split()   # 윈도우는 미리 곱한 BGRA 를 받습니다.
        data = Image.merge("RGBA", (blue, green, red, alpha)).tobytes()

        header = self.BitmapInfoHeader()
        header.biSize = ctypes.sizeof(header)
        header.biWidth, header.biHeight = width, -height          # 음수 = 위에서 아래로
        header.biPlanes, header.biBitCount = 1, 32
        screen = self.user32.GetDC(None)
        memory = self.gdi32.CreateCompatibleDC(screen)
        bits = ctypes.c_void_p()
        bitmap = self.gdi32.CreateDIBSection(memory, ctypes.byref(header), 0,
                                             ctypes.byref(bits), None, 0)
        try:
            if not bitmap:
                raise OSError("비트맵을 만들지 못했습니다.")
            ctypes.memmove(bits, data, len(data))
            previous = self.gdi32.SelectObject(memory, bitmap)
            blend = self.BlendFunction(0, 0, 255, 1)              # AC_SRC_OVER, AC_SRC_ALPHA
            ok = self.user32.UpdateLayeredWindow(
                self.hwnd, screen, ctypes.byref(wintypes.POINT(int(x), int(y))),
                ctypes.byref(wintypes.SIZE(width, height)), memory,
                ctypes.byref(wintypes.POINT(0, 0)), 0, ctypes.byref(blend), 2)  # ULW_ALPHA
            self.gdi32.SelectObject(memory, previous)
            if not ok:
                raise OSError(f"UpdateLayeredWindow 실패 ({ctypes.GetLastError()})")
        finally:
            if bitmap:
                self.gdi32.DeleteObject(bitmap)
            self.gdi32.DeleteDC(memory)
            self.user32.ReleaseDC(None, screen)


# --------------------------------------------------------------------- 위젯

LOGIN_MESSAGE = ("로그인이 풀렸습니다.\n"
                 "브라우저에서 로그인하면 자동으로 다시 연결됩니다.\n"
                 "로그인 창이 안 보이면 여기를 클릭하세요.")
REFRESH_PENDING_MESSAGE = ("토큰 갱신에 실패해 다시 시도합니다.\n"
                           "로그인할 필요는 없습니다.")
LOGIN_CHECK_MESSAGE = ("토큰 갱신이 계속 실패합니다.\n"
                       "로그인이 끊겼을 수 있습니다.\n"
                       "여기를 클릭해 로그인해 주세요.")


class UsageWidget:
    def __init__(self, config: dict):
        import tkinter as tk

        enable_dpi_awareness()
        self.tk = tk
        self.config = config
        self.gauges = []           # 표시할 항목 (숨긴 항목 제외)
        self.all_gauges = []       # 원형 표시 항목을 고를 때 쓰는 전체 목록
        self.session_summary = None
        self._session_request = None
        self._session_wake = threading.Event()
        self.error = None
        self.login_needed = False
        self.login_opened = False
        self.refresh_failures = 0  # 갱신이 연달아 실패한 횟수
        self.update_available = None   # 저장소에 올라온 더 새로운 버전 번호
        self.update_busy = False
        self.next_update_check = time.time() + UPDATE_FIRST_DELAY
        self.chat_busy = False         # 자동 채팅을 보내는 중
        self.chat_dialog = None
        self.updated_at = None
        self.next_fetch = 0.0
        self.backoff = 0
        self.fetching = False
        self.anchor = None         # 카드(클래식) 또는 원(원형)의 왼쪽 위. 실제 화면 픽셀 좌표.
        self.drag_origin = None
        self.dragged = False
        self.resize_origin = None
        self.grip = None           # 크기 조절 손잡이 (창 안 좌표)
        self.expanded = False      # 원형 디자인에서 상세 카드가 열려 있는지
        self.pinned = False        # 클릭으로 열어 고정했는지
        self.hover_since = None
        self.leave_since = None
        self.window_rect = None    # 지금 창의 (x, y, 너비, 높이)
        self.ring_center = None    # 원의 중심 (화면 좌표)
        self.ring_radius = 0
        self.card_rect = None      # 열린 상세 카드 (화면 좌표)
        self.sessions_rect = None  # 세션 목록을 여닫는 행 (화면 좌표)
        self.sessions_press = None
        self.sessions_click_xy = None
        self.last_scene = None
        self.photo = None
        self.layered = None

        x, y = config.get("x"), config.get("y")
        if x is not None and y is not None:
            self.anchor = (int(x), int(y))

        self.root = tk.Tk()
        self.root.title("Claude 사용량")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", bool(config.get("topmost", True)))
        self.root.configure(bg="#000000")

        self.canvas = tk.Canvas(self.root, highlightthickness=0, bd=0, bg="#000000",
                                width=10, height=10)
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<Button-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Button-3>", self.on_menu)
        self.canvas.bind("<Control-MouseWheel>", self.on_wheel)
        self.root.bind("<Escape>", lambda _event: self.quit())

        try:
            self.layered = LayeredWindow(self.root)
        except (OSError, AttributeError, ValueError) as exc:
            log_error(f"픽셀 투명 창을 만들지 못해 일반 창으로 그립니다: {exc}")

        self.menu = self.build_menu()
        self.redraw()
        if self.anchor and not point_on_screen(*self.anchor):
            self.reset_position()  # 모니터 구성이 바뀌어 화면 밖에 있으면 되돌립니다.
        self.start_session_tracking()
        self.request_fetch()
        self.root.after(1000, self.tick)
        self.root.after(HOVER_POLL_MS, self.hover_tick)
        threading.Thread(target=self.watch_credentials, daemon=True).start()
        report_started()
        if old_path().exists():            # 방금 업데이트됐으면 이전 버전 파일을 정리합니다.
            threading.Thread(target=finish_update,
                             args=(bool(self.config.get("update_keep_backup")),), daemon=True).start()
        self.test_autoinstall = os.environ.get(UPDATE_TEST_ENV) == "1"
        if self.test_autoinstall:
            self.next_update_check = 0

    # -- 모양 / 색 / 크기 ----------------------------------------------------

    def design(self) -> str:
        name = self.config.get("design")
        return name if name in LAYOUTS else "classic"

    def palette_name(self) -> str:
        name = self.config.get("palette")
        if name in PALETTES:
            return name
        return "dark" if self.design() == "classic" else "claude"

    def palette(self) -> dict:
        return PALETTES[self.palette_name()]

    def bg_alpha(self) -> float:
        try:
            return max(0.0, min(1.0, float(self.config.get("alpha", 1.0))))
        except (TypeError, ValueError):
            return 1.0

    def scale(self) -> float:
        try:
            value = float(self.config["scales"].get(self.design(), 1.0))
        except (TypeError, ValueError):
            value = 1.0
        return max(MIN_SCALE, min(MAX_SCALE, value))

    def card_scale(self) -> float:
        """원형 모양의 상세 카드 크기. 따로 정하지 않았으면 링 크기를 따라갑니다."""
        value = self.config["card_scales"].get(self.design())
        if value is None:
            return self.scale()
        try:
            return max(MIN_SCALE, min(MAX_SCALE, float(value)))
        except (TypeError, ValueError):
            return self.scale()

    def set_card_scale(self, value, save=True):
        if value is None:                      # 링 크기와 같게
            self.config["card_scales"].pop(self.design(), None)
        else:
            value = max(MIN_SCALE, min(MAX_SCALE, float(value)))
            self.config["card_scales"][self.design()] = round(value, 3)
        self.redraw()
        if save:
            save_config(self.config)

    def card_size_value(self) -> int:
        """메뉴에 표시할 카드 크기. 0 은 '링 크기와 같게'."""
        if self.config["card_scales"].get(self.design()) is None:
            return 0
        return int(round(self.card_scale() * 100))

    def set_clear_text(self, mode):
        self.config["clear_text"] = mode
        save_config(self.config)
        self.redraw()

    def toggle_outline(self):
        self.config["text_outline"] = bool(self.outline_var.get())
        save_config(self.config)
        self.redraw()

    def set_design(self, name):
        self.config["design"] = name
        self.expanded = self.pinned = False
        save_config(self.config)
        self.redraw()

    def set_palette(self, name):
        self.config["palette"] = name
        save_config(self.config)
        self.redraw()

    def set_scale(self, value, save=True):
        value = max(MIN_SCALE, min(MAX_SCALE, float(value)))
        self.config["scales"][self.design()] = round(value, 3)
        self.redraw()
        if save:
            save_config(self.config)

    def on_wheel(self, event):
        step = 1.1 if event.delta > 0 else 1 / 1.1
        if self.card_rect:                     # 열린 상세 카드 위에서는 카드 크기만
            left, top, right, bottom = self.card_rect
            if left <= event.x_root <= right and top <= event.y_root <= bottom:
                self.set_card_scale(self.card_scale() * step)
                return
        self.set_scale(self.scale() * step)

    def set_ring_key(self, slot, key):
        keys = list(self.config.get("ring_keys") or [])
        while len(keys) <= slot:
            keys.append("")
        keys[slot] = key
        self.config["ring_keys"] = keys
        save_config(self.config)
        self.redraw()

    # -- 메뉴 ---------------------------------------------------------------

    def build_menu(self):
        tk = self.tk
        menu = tk.Menu(self.root, tearoff=0)
        if self.update_available:
            menu.add_command(label=f"새 버전 {self.update_available} 설치하기",
                             command=self.install_update)
            menu.add_separator()
        menu.add_command(label="지금 새로고침", command=self.request_fetch)
        menu.add_command(label="토큰 갱신", command=self.refresh_token)
        menu.add_command(label="다시 로그인", command=self.open_login)
        self.auto_login_var = tk.BooleanVar(value=bool(self.config.get("auto_login", True)))
        menu.add_checkbutton(label="로그인이 풀리면 로그인 창 자동으로 열기",
                             variable=self.auto_login_var, command=self.toggle_auto_login)
        menu.add_separator()

        design_menu = tk.Menu(menu, tearoff=0)
        self.design_var = tk.StringVar(value=self.design())
        for name, layout in LAYOUTS.items():
            design_menu.add_radiobutton(label=layout["name"], value=name, variable=self.design_var,
                                        command=lambda n=name: self.set_design(n))
        menu.add_cascade(label="모양", menu=design_menu)

        palette_menu = tk.Menu(menu, tearoff=0)
        self.palette_var = tk.StringVar(value=self.palette_name())
        for name, palette in PALETTES.items():
            palette_menu.add_radiobutton(label=palette["name"], value=name, variable=self.palette_var,
                                         command=lambda n=name: self.set_palette(n))
        menu.add_cascade(label="색상", menu=palette_menu)

        size_menu = tk.Menu(menu, tearoff=0)
        self.size_var = tk.IntVar(value=int(round(self.scale() * 100)))
        for percent in SIZE_PRESETS:
            size_menu.add_radiobutton(label=f"{percent}%", value=percent, variable=self.size_var,
                                      command=lambda p=percent: self.set_scale(p / 100.0))
        size_menu.add_separator()
        if self.design() == "classic":
            hint = "Ctrl+휠 또는 오른쪽 아래 모서리를 끌어도 됩니다"
        else:
            hint = "링 위에서 Ctrl+휠로도 조절됩니다"
        size_menu.add_command(label=hint, state="disabled")
        menu.add_cascade(label="크기" if self.design() == "classic" else "링 크기", menu=size_menu)

        card_menu = tk.Menu(menu, tearoff=0)
        self.card_size_var = tk.IntVar(value=self.card_size_value())
        card_menu.add_radiobutton(label="링 크기와 같게", value=0, variable=self.card_size_var,
                                  command=lambda: self.set_card_scale(None))
        card_menu.add_separator()
        for percent in CARD_SIZE_PRESETS:
            card_menu.add_radiobutton(label=f"{percent}%", value=percent, variable=self.card_size_var,
                                      command=lambda p=percent: self.set_card_scale(p / 100.0))
        card_menu.add_separator()
        card_menu.add_command(label="카드 위에서 Ctrl+휠, 또는 카드 모서리를 끌어도 됩니다",
                              state="disabled")
        if self.design() != "classic":
            menu.add_cascade(label="상세 카드 크기", menu=card_menu)

        alpha_menu = tk.Menu(menu, tearoff=0)
        self.alpha_var = tk.IntVar(value=int(round(self.bg_alpha() * 100)))
        for percent, label in OPACITY_PRESETS:
            alpha_menu.add_radiobutton(
                label=label, value=percent, variable=self.alpha_var,
                command=lambda p=percent: self.set_alpha(p / 100.0),
            )
        alpha_menu.add_separator()
        alpha_menu.add_command(label="투명할 때 글자", state="disabled")
        mode = self.config.get("clear_text")
        self.clear_text_var = tk.StringVar(value=mode if mode in CLEAR_TEXT_MODES else "black")
        for mode, label in CLEAR_TEXT_MODES.items():
            alpha_menu.add_radiobutton(label=label, value=mode, variable=self.clear_text_var,
                                       command=lambda m=mode: self.set_clear_text(m))
        alpha_menu.add_separator()
        self.outline_var = tk.BooleanVar(value=bool(self.config.get("text_outline", True)))
        alpha_menu.add_checkbutton(label="글자 테두리 (검정 글씨엔 흰 테두리)",
                                   variable=self.outline_var, command=self.toggle_outline)
        menu.add_cascade(label="배경 투명도", menu=alpha_menu)

        pace_menu = tk.Menu(menu, tearoff=0)
        self.pace_var = tk.StringVar(value=self.config["pace_style"])
        for style, label in (("shade", "연한 영역"), ("line", "선만"), ("off", "끄기")):
            pace_menu.add_radiobutton(label=label, value=style, variable=self.pace_var,
                                      command=lambda: self.set_display_option("pace_style", self.pace_var.get()))
        menu.add_cascade(label="페이스 표시", menu=pace_menu)
        menu.add_cascade(label="세션별 사용량", menu=self.build_sessions_menu())
        menu.add_cascade(label="원형에 표시할 항목", menu=self.build_ring_menu())
        self.hover_var = tk.BooleanVar(value=bool(self.config.get("hover_open", True)))
        menu.add_checkbutton(label="원형: 마우스를 가까이 대면 상세 보기",
                             variable=self.hover_var, command=self.toggle_hover)
        menu.add_separator()

        interval_menu = tk.Menu(menu, tearoff=0)
        self.interval_var = tk.IntVar(value=int(self.config["interval"]))
        for seconds, label in ((180, "3분"), (300, "5분"), (600, "10분"), (1800, "30분")):
            interval_menu.add_radiobutton(
                label=label, value=seconds, variable=self.interval_var,
                command=lambda s=seconds: self.set_interval(s),
            )
        menu.add_cascade(label="갱신 주기", menu=interval_menu)

        self.topmost_var = tk.BooleanVar(value=bool(self.config.get("topmost", True)))
        menu.add_checkbutton(label="항상 위에 표시", variable=self.topmost_var, command=self.toggle_topmost)

        startup_menu = tk.Menu(menu, tearoff=0)
        self.startup_var = tk.IntVar(
            value=int(self.config.get("startup_delay", 0)) if startup_installed() else -1)
        for seconds, label in ((-1, "사용 안 함"), (0, "즉시"), (30, "30초 후"),
                               (60, "1분 후"), (180, "3분 후")):
            startup_menu.add_radiobutton(
                label=label, value=seconds, variable=self.startup_var,
                command=lambda s=seconds: self.set_startup(s),
            )
        menu.add_cascade(label="윈도우 시작 시 실행", menu=startup_menu)

        update_menu = tk.Menu(menu, tearoff=0)
        if self.update_available:
            update_menu.add_command(label=f"새 버전 {self.update_available} 설치하기",
                                    command=self.install_update)
            update_menu.add_separator()
        update_menu.add_command(label="지금 업데이트 확인", command=self.check_update)
        self.auto_update_var = tk.BooleanVar(value=bool(self.config.get("auto_update", True)))
        update_menu.add_checkbutton(label="새 버전이 있는지 자동으로 확인 (12시간마다)",
                                    variable=self.auto_update_var, command=self.toggle_auto_update)
        self.keep_backup_var = tk.BooleanVar(value=bool(self.config.get("update_keep_backup")))
        update_menu.add_checkbutton(label="업데이트할 때 이전 버전 남기기 (.bak)",
                                    variable=self.keep_backup_var, command=self.toggle_keep_backup)
        if backup_path().is_file():
            update_menu.add_command(label="이전 버전으로 되돌리기", command=self.rollback_update)
        update_menu.add_separator()
        update_menu.add_command(label=f"지금 버전: {APP_VERSION}", state="disabled")
        menu.add_cascade(label="업데이트" + (" (새 버전 있음)" if self.update_available else ""),
                         menu=update_menu)

        chat_menu = tk.Menu(menu, tearoff=0)
        chat_menu.add_command(label=self.chat_status_text(), state="disabled")
        if self.config.get("auto_chat_result"):
            chat_menu.add_command(label=f"마지막: {self.config['auto_chat_result']}", state="disabled")
        chat_menu.add_separator()
        chat_menu.add_command(label="설정…", command=self.open_chat_settings)
        chat_menu.add_command(label="지금 한 번 보내기", command=self.send_chat_now,
                              state="disabled" if self.chat_busy else "normal")
        if self.config["auto_chat"]["mode"] != "off":
            chat_menu.add_command(label="자동 채팅 끄기", command=self.turn_off_chat)
        menu.add_cascade(label="자동 채팅 (5시간 창 미리 시작)", menu=chat_menu)
        menu.add_command(label="설명서 열기", command=self.open_manual)
        menu.add_separator()
        menu.add_cascade(label="표시 항목", menu=self.build_items_menu())
        menu.add_command(label="위치 초기화", command=self.reset_position)
        menu.add_command(label="종료", command=self.quit)
        return menu

    def set_display_option(self, key, value):
        self.config[key] = value
        save_config(self.config)
        if key in ("sessions_show", "sessions_window", "sessions_other"):
            self.request_session_summary()
        self.redraw()

    def build_sessions_menu(self):
        tk = self.tk
        menu = tk.Menu(self.root, tearoff=0)
        self.sessions_show_var = tk.BooleanVar(value=self.config["sessions_show"])
        self.sessions_open_var = tk.BooleanVar(value=self.config["sessions_open"])
        self.sessions_window_var = tk.StringVar(value=self.config["sessions_window"])
        self.sessions_count_var = tk.IntVar(value=self.config["sessions_count"])
        self.sessions_other_var = tk.BooleanVar(value=self.config["sessions_other"])
        menu.add_checkbutton(label="보기", variable=self.sessions_show_var,
                             command=lambda: self.set_display_option("sessions_show", self.sessions_show_var.get()))
        menu.add_checkbutton(label="목록 펼치기", variable=self.sessions_open_var,
                             command=lambda: self.set_display_option("sessions_open", self.sessions_open_var.get()))
        menu.add_separator()
        for key in ("five_hour", "seven_day"):
            menu.add_radiobutton(label=f"기준: {LABELS[key]} 창", value=key, variable=self.sessions_window_var,
                                 command=lambda k=key: self.set_display_option("sessions_window", k))
        menu.add_separator()
        for n in (3, 5, 8):
            menu.add_radiobutton(label=f"표시 개수 {n}", value=n, variable=self.sessions_count_var,
                                 command=lambda count=n: self.set_display_option("sessions_count", count))
        menu.add_separator()
        menu.add_checkbutton(label="GPT 등 Claude 외 모델 표시", variable=self.sessions_other_var,
                             command=lambda: self.set_display_option("sessions_other", self.sessions_other_var.get()))
        return menu

    def build_ring_menu(self):
        """원형 디자인의 가운데(주) 항목과 듀얼 링의 안쪽 항목을 고르는 메뉴."""
        tk = self.tk
        menu = tk.Menu(self.root, tearoff=0)
        if not self.all_gauges:
            menu.add_command(label="(아직 불러오지 않음)", state="disabled")
            return menu
        keys = self.ring_keys()
        self.ring_vars = []
        for slot, title in ((0, "가운데 · 바깥 링"), (1, "안쪽 링 (듀얼 링)")):
            sub = tk.Menu(menu, tearoff=0)
            var = tk.StringVar(value=keys[slot] if slot < len(keys) else "")
            self.ring_vars.append(var)
            for key, label, _p, _r in self.all_gauges:
                sub.add_radiobutton(label=label, value=key, variable=var,
                                    command=lambda s=slot, k=key: self.set_ring_key(s, k))
            menu.add_cascade(label=title, menu=sub)
        return menu

    def on_menu(self, event):
        # 서버 항목이 바뀔 수 있으므로 메뉴를 매번 다시 만듭니다.
        self.menu = self.build_menu()
        try:
            self.menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.menu.grab_release()

    def apply_preferences(self, gauges):
        """사용자가 지정한 이름을 입히고, 숨기기로 한 항목을 제외합니다."""
        custom = self.config.get("labels", {})
        hidden = set(self.config.get("hidden", []))
        self.all_keys = [(key, label) for key, label, _p, _r in gauges]
        self.all_gauges = [(key, custom.get(key, label), percent, reset)
                           for key, label, percent, reset in gauges]
        return [gauge for gauge in self.all_gauges if gauge[0] not in hidden]

    def build_items_menu(self):
        """서버가 내려준 항목을 켜고 끌 수 있는 메뉴."""
        tk = self.tk
        menu = tk.Menu(self.root, tearoff=0)
        keys = getattr(self, "all_keys", [])
        if not keys:
            menu.add_command(label="(아직 불러오지 않음)", state="disabled")
            return menu
        hidden = set(self.config.get("hidden", []))
        custom = self.config.get("labels", {})
        self.item_vars = {}
        for key, label in keys:
            var = tk.BooleanVar(value=key not in hidden)
            self.item_vars[key] = var
            menu.add_checkbutton(
                label=f"{custom.get(key, label)}  ({key})", variable=var,
                command=lambda k=key: self.toggle_item(k),
            )
        return menu

    def toggle_item(self, key):
        hidden = set(self.config.get("hidden", []))
        if self.item_vars[key].get():
            hidden.discard(key)
        else:
            hidden.add(key)
        self.config["hidden"] = sorted(hidden)
        save_config(self.config)
        self.gauges = [g for g in self.gauges if g[0] not in hidden]
        self.request_fetch()

    def toggle_auto_login(self):
        self.config["auto_login"] = bool(self.auto_login_var.get())
        save_config(self.config)

    def toggle_hover(self):
        self.config["hover_open"] = bool(self.hover_var.get())
        save_config(self.config)

    def refresh_token(self):
        """Claude Code 를 잠깐 실행해 액세스 토큰을 갱신합니다."""
        if getattr(self, "refreshing", False):
            return
        self.refreshing = True
        self.error = "토큰 갱신 중…"
        self.redraw()
        threading.Thread(target=self._refresh_worker, daemon=True).start()

    def _refresh_worker(self):
        ok, detail = False, "알 수 없는 오류"
        try:
            ok, detail = refresh_token_via_cli()
        except Exception:
            log_error(traceback.format_exc())
            detail = "예기치 못한 오류가 났습니다.\nerror.log 를 확인해 주세요."
        self.root.after(0, self._refresh_done, ok, detail)

    def _refresh_done(self, ok, detail=""):
        from tkinter import messagebox
        self.refreshing = False
        self.error = None
        if ok:
            self.request_fetch()
        else:
            self.redraw()
            messagebox.showwarning("토큰 갱신", detail)

    # -- 업데이트 ------------------------------------------------------------

    def toggle_auto_update(self):
        self.config["auto_update"] = bool(self.auto_update_var.get())
        self.next_update_check = time.time() + UPDATE_FIRST_DELAY
        save_config(self.config)

    def check_update(self, manual=True):
        """저장소에 새 버전이 있는지 봅니다. 자동 확인은 알림만 하고 설치하지 않습니다."""
        if self.update_busy:
            return
        self.update_busy = True
        self.next_update_check = time.time() + UPDATE_CHECK_EVERY
        threading.Thread(target=self._check_worker, args=(manual,), daemon=True).start()

    def _check_worker(self, manual):
        version, error = None, None
        try:
            latest = latest_version()
            version = latest if is_newer(latest) else None
        except urllib.error.HTTPError as exc:
            error = f"서버 응답 {exc.code}"
        except urllib.error.URLError as exc:
            error = f"네트워크에 연결하지 못했습니다: {exc.reason}"
        except (WidgetError, OSError, ValueError) as exc:
            error = str(exc)
        self.root.after(0, self._check_done, manual, version, error)

    def _check_done(self, manual, version, error):
        from tkinter import messagebox
        self.update_busy = False
        if error:
            log_error(f"업데이트 확인 실패: {error}")
        else:
            self.update_available = version
        self.redraw()
        if self.test_autoinstall and version:
            self.install_update(confirm=False)
            return
        if not manual:
            return
        if error:
            messagebox.showwarning("업데이트 확인", f"업데이트를 확인하지 못했습니다.\n\n{error}")
        elif version:
            self.install_update()
        else:
            messagebox.showinfo("업데이트 확인", f"최신 버전입니다. (지금 버전 {APP_VERSION})")

    def toggle_keep_backup(self):
        self.config["update_keep_backup"] = bool(self.keep_backup_var.get())
        save_config(self.config)

    def install_update(self, confirm=True):
        from tkinter import messagebox
        if self.update_busy:
            return
        version = self.update_available or "새"
        keep = ("지금 버전은 .bak 로 남아, 우클릭 → 업데이트 → 이전 버전으로 되돌리기 로 돌아갈 수 "
                "있습니다." if self.config.get("update_keep_backup")
                else "새 버전이 제대로 뜨지 않으면 자동으로 지금 버전으로 되돌립니다.")
        if confirm and not messagebox.askyesno(
                "업데이트", f"{version} 버전을 설치할까요?\n\n"
                            f"서명을 확인한 뒤 설치하고 위젯이 다시 시작됩니다.\n{keep}"):
            return
        self.update_busy = True
        self.error = "새 버전을 받는 중…"
        self.redraw()
        threading.Thread(target=self._install_worker, daemon=True).start()

    def _install_worker(self):
        try:
            version, content = fetch_verified_update()
            install_update(content)
        except urllib.error.HTTPError as exc:
            self.root.after(0, self._update_failed, f"새 버전을 받지 못했습니다 (서버 응답 {exc.code}).")
        except urllib.error.URLError as exc:
            self.root.after(0, self._update_failed, f"네트워크에 연결하지 못했습니다: {exc.reason}")
        except (WidgetError, OSError, ValueError) as exc:
            self.root.after(0, self._update_failed, str(exc))
        except Exception:
            log_error(traceback.format_exc())
            self.root.after(0, self._update_failed, "예기치 못한 오류가 났습니다. error.log 를 확인해 주세요.")
        else:
            log_error(f"업데이트 설치: {APP_VERSION} → {version}")
            self.root.after(0, self._relaunch, restore_backup, f"{version} 버전")

    def rollback_update(self):
        from tkinter import messagebox
        if self.update_busy:
            return
        if not messagebox.askyesno("이전 버전으로 되돌리기",
                                   "이전 버전(.bak)으로 바꾸고 위젯을 다시 시작할까요?\n"
                                   "지금 버전은 .bak 로 남습니다."):
            return
        self.update_busy = True
        if swap_with_backup():
            self._relaunch(swap_with_backup, "이전 버전")
        else:
            self._update_failed("이전 버전으로 바꾸지 못했습니다. error.log 를 확인해 주세요.")

    def _relaunch(self, undo, what):
        """바뀐 파일로 새 위젯을 띄우고, 제대로 뜨면 이 위젯을 닫습니다. 안 뜨면 undo 로 되돌립니다."""
        marker = config_dir() / "update_started.txt"
        try:
            config_dir().mkdir(parents=True, exist_ok=True)
            marker.unlink(missing_ok=True)
        except OSError:
            pass
        save_config(self.config)
        try:
            proc = launch_updated(marker)
        except OSError as exc:
            undo()
            self._update_failed(f"{what}을 실행하지 못해 원래대로 되돌렸습니다.\n{exc}")
            return
        self.root.withdraw()
        self._wait_for_relaunch(proc, marker, undo, what, time.time() + UPDATE_START_TIMEOUT)

    def _wait_for_relaunch(self, proc, marker, undo, what, deadline):
        if marker.is_file():
            try:
                marker.unlink()
            except OSError:
                pass
            self.root.destroy()            # 새 위젯이 떴으니 이 위젯은 닫습니다.
            return
        if proc.poll() is None and time.time() < deadline:
            self.root.after(250, self._wait_for_relaunch, proc, marker, undo, what, deadline)
            return
        if proc.poll() is None:
            stop_process_tree(proc)
        restored = undo()
        log_error(f"{what}이 제대로 시작되지 않았습니다. 되돌림: {'성공' if restored else '실패'}")
        self.root.deiconify()
        self.last_scene = None
        self._update_failed(f"{what}이 제대로 시작되지 않아 "
                            + ("원래대로 되돌렸습니다." if restored
                               else "되돌리지 못했습니다. 폴더의 .bak 파일을 확인해 주세요."))

    # -- 자동 채팅 / 설명서 ----------------------------------------------------

    def chat_status_text(self) -> str:
        cfg = self.config["auto_chat"]
        if cfg["mode"] == "off":
            return "지금: 꺼짐"
        if cfg["mode"] == "interval":
            rule = f"매일 {cfg['start']}부터 {cfg['every']}시간마다"
        else:
            rule = "매일 " + ", ".join(cfg["times"])
        upcoming = next_chat_slot(cfg, datetime.now())
        return f"지금: {rule}" + (f" · 다음 {upcoming:%H:%M}" if upcoming else "")

    def auto_chat_tick(self):
        cfg = self.config["auto_chat"]
        if cfg["mode"] == "off" or self.chat_busy:
            return
        slot = due_chat_slot(cfg, datetime.now(), self.config.get("auto_chat_last", 0.0))
        if slot:
            self.config["auto_chat_last"] = slot.timestamp()   # 먼저 적어 두어 두 번 보내지 않습니다.
            save_config(self.config)
            self.start_auto_chat(scheduled=True)

    def start_auto_chat(self, scheduled):
        self.chat_busy = True
        threading.Thread(target=self._chat_worker, args=(scheduled,), daemon=True).start()

    def _chat_worker(self, scheduled):
        cfg = self.config["auto_chat"]
        stamp = datetime.now().strftime("%H:%M")
        sent = False
        try:
            active = False
            if scheduled and cfg["skip_active"]:
                try:
                    active = five_hour_active(fetch_with_recovery())
                except Exception as exc:          # 확인하지 못하면 그냥 보냅니다.
                    log_error(f"자동 채팅 전 사용량 확인 실패: {exc}")
            if active:
                result = f"{stamp} 건너뜀 (5시간 창이 이미 진행 중)"
            else:
                reply = send_auto_chat(cfg["message"])
                result = f"{stamp} 보냄" + (f" · 답: {reply}" if reply else "")
                sent = True
        except WidgetError as exc:
            result = f"{stamp} 실패: {exc.args[0].splitlines()[0]}"
        except Exception:
            log_error(traceback.format_exc())
            result = f"{stamp} 실패: 예기치 못한 오류"
        self.root.after(0, self._chat_done, result, sent, scheduled)

    def _chat_done(self, result, sent, scheduled=True):
        from tkinter import messagebox
        self.chat_busy = False
        self.config["auto_chat_result"] = result
        save_config(self.config)
        log_error(f"자동 채팅: {result}")
        if sent:
            self.next_fetch = min(self.next_fetch, time.time() + 5)   # 새 5시간 창을 곧 보여줍니다.
        self.redraw()
        if not scheduled:            # 직접 보낸 것은 결과를 바로 알려줍니다.
            if sent:
                messagebox.showinfo("자동 채팅", f"보냈습니다.\n\n{result}\n\n"
                                               "5시간 창이 진행 중이 아니었다면 지금부터 5시간 창이 "
                                               "시작됐고, 몇 초 뒤 위젯에 리셋 시간이 나타납니다.")
            else:
                messagebox.showwarning("자동 채팅", f"보내지 못했습니다.\n\n{result}")

    def send_chat_now(self):
        from tkinter import messagebox
        if self.chat_busy:
            return
        if messagebox.askyesno("자동 채팅", "지금 짧은 메시지를 한 번 보낼까요?\n\n"
                                         "5시간 창이 진행 중이 아니면 지금부터 5시간 창이 시작됩니다.\n"
                                         "가장 가벼운 모델(Haiku)로 보내서 사용량은 아주 조금만 씁니다."):
            self.start_auto_chat(scheduled=False)

    def turn_off_chat(self):
        self.config["auto_chat"]["mode"] = "off"
        save_config(self.config)
        self.redraw()

    def open_chat_settings(self):
        """자동 채팅 설정 창."""
        tk = self.tk
        from tkinter import messagebox
        if self.chat_dialog is not None and self.chat_dialog.winfo_exists():
            self.chat_dialog.lift()
            return
        cfg = dict(self.config["auto_chat"])
        win = tk.Toplevel(self.root)
        self.chat_dialog = win
        win.title("자동 채팅 설정")
        win.resizable(False, False)
        win.attributes("-topmost", True)
        font, small = (UI_FONT, 10), (UI_FONT, 9)
        body = tk.Frame(win, padx=18, pady=14)
        body.pack(fill="both")
        tk.Label(body, justify="left", wraplength=400, font=small, fg="#555555", text=(
            "5시간 사용 창은 첫 메시지를 보낸 때부터 시작됩니다. 정해 둔 시각에 아주 짧은 "
            "메시지를 보내 창을 미리 시작시켜 두면, 일을 시작할 즈음 창이 리셋되어 손해가 "
            "줄어듭니다. 가장 가벼운 모델(Haiku)로 보내 사용량은 아주 조금만 씁니다.\n"
            "위젯이 켜져 있어야 보내집니다. PC 가 꺼져 있거나 절전 중이었으면, 30분 안에 "
            "깨어났을 때만 늦게라도 보냅니다.")).pack(anchor="w")

        mode = tk.StringVar(value=cfg["mode"])
        start = tk.StringVar(value=cfg["start"])
        every = tk.StringVar(value=str(cfg["every"]))
        times = tk.StringVar(value=", ".join(cfg["times"]))
        skip = tk.BooleanVar(value=cfg["skip_active"])
        message = tk.StringVar(value=cfg["message"])
        preview = tk.StringVar()

        tk.Radiobutton(body, text="끄기", variable=mode, value="off", font=font).pack(anchor="w", pady=(10, 0))
        tk.Radiobutton(body, text="기준 시각부터 몇 시간마다", variable=mode, value="interval",
                       font=font).pack(anchor="w", pady=(4, 0))
        row = tk.Frame(body)
        row.pack(anchor="w", padx=26)
        tk.Label(row, text="매일", font=font).pack(side="left")
        tk.Entry(row, textvariable=start, width=6, font=font, justify="center").pack(side="left", padx=4)
        tk.Label(row, text="부터", font=font).pack(side="left")
        tk.Spinbox(row, from_=1, to=24, textvariable=every, width=3, font=font,
                   justify="center").pack(side="left", padx=4)
        tk.Label(row, text="시간마다 (그날 자정까지)", font=font).pack(side="left")
        tk.Radiobutton(body, text="직접 정한 시각에", variable=mode, value="times",
                       font=font).pack(anchor="w", pady=(6, 0))
        row = tk.Frame(body)
        row.pack(anchor="w", padx=26)
        tk.Entry(row, textvariable=times, width=30, font=font).pack(side="left")
        tk.Label(row, text="쉼표로 구분 (예: 07:00, 12:30)", font=small, fg="#777777").pack(side="left", padx=6)

        tk.Checkbutton(body, text="5시간 창이 이미 진행 중이면 보내지 않기 (권장)", variable=skip,
                       font=font).pack(anchor="w", pady=(10, 0))
        row = tk.Frame(body)
        row.pack(anchor="w", pady=(4, 0))
        tk.Label(row, text="보낼 메시지", font=font).pack(side="left")
        tk.Entry(row, textvariable=message, width=20, font=font).pack(side="left", padx=6)
        tk.Label(body, textvariable=preview, font=(UI_FONT, 10, "bold"), fg="#B5532F", justify="left",
                 wraplength=400).pack(anchor="w", pady=(10, 0))

        def current():
            new = {"mode": mode.get(), "start": start.get(), "every": every.get(),
                   "times": [t for t in re.split(r"[,\s]+", times.get()) if t],
                   "skip_active": skip.get(), "message": message.get()}
            if new["mode"] == "interval":
                if not parse_hhmm(new["start"]):
                    return None, "기준 시각을 07:00 처럼 적어 주세요."
                if not str(new["every"]).strip().isdigit() or not 1 <= int(new["every"]) <= 24:
                    return None, "간격은 1~24 시간으로 적어 주세요."
            if new["mode"] == "times":
                bad = [t for t in new["times"] if not parse_hhmm(t)]
                if bad:
                    return None, f"시각을 읽지 못했습니다: {', '.join(bad)}  (07:00 처럼 적어 주세요)"
                if not new["times"]:
                    return None, "보낼 시각을 하나 이상 적어 주세요."
            return clean_auto_chat(new), None

        def refresh(*_args):
            new, error = current()
            if error:
                preview.set(error)
            elif new["mode"] == "off":
                preview.set("자동 채팅을 보내지 않습니다.")
            else:
                preview.set("매일 보낼 시각: " + " · ".join(map(format_hhmm, daily_chat_times(new))))

        for var in (mode, start, every, times):
            var.trace_add("write", refresh)
        refresh()

        def save():
            new, error = current()
            if error:
                messagebox.showwarning("자동 채팅 설정", error, parent=win)
                return
            self.config["auto_chat"] = new
            self.config["auto_chat_last"] = time.time()   # 이미 지난 시각은 소급해서 보내지 않습니다.
            save_config(self.config)
            win.destroy()
            self.redraw()

        buttons = tk.Frame(body)
        buttons.pack(anchor="e", pady=(14, 0))
        tk.Button(buttons, text="저장", width=9, font=font, command=save).pack(side="left", padx=4)
        tk.Button(buttons, text="취소", width=9, font=font, command=win.destroy).pack(side="left")
        if self.anchor:
            x, y = (int(v) for v in self.anchor)
            win.geometry(f"+{max(0, x - 200)}+{max(0, y + 40)}")
        win.focus_force()

    def open_manual(self):
        """설명서 PDF 를 이 PC 의 PDF 프로그램으로 엽니다. 없으면 저장소에서 받아 엽니다."""
        local = manual_file()
        if local:
            self._open_pdf(local)
            return
        self.error = "설명서를 받는 중…"
        self.redraw()
        threading.Thread(target=self._manual_worker, daemon=True).start()

    def _manual_worker(self):
        try:
            path, problem = download_manual(), None
        except urllib.error.URLError as exc:
            path, problem = None, f"네트워크에 연결하지 못했습니다: {getattr(exc, 'reason', exc)}"
        except (WidgetError, OSError, ValueError) as exc:
            path, problem = None, str(exc)
        self.root.after(0, self._manual_done, path, problem)

    def _manual_done(self, path, problem):
        from tkinter import messagebox
        self.error = None
        self.redraw()
        if path:
            self._open_pdf(path)
        else:
            messagebox.showerror("설명서", f"설명서를 받지 못했습니다.\n\n{problem}")

    def _open_pdf(self, path):
        from tkinter import messagebox
        try:
            os.startfile(str(path))
        except (OSError, AttributeError) as exc:
            messagebox.showerror("설명서", f"설명서를 열지 못했습니다.\n{path}\n\n{exc}\n\n"
                                         "PDF 를 볼 프로그램(Edge 등)이 있는지 확인해 주세요.")

    def _update_failed(self, message):
        from tkinter import messagebox
        self.update_busy = False
        self.error = None
        self.redraw()
        log_error(f"업데이트 실패: {message}")
        messagebox.showerror("업데이트", f"업데이트하지 못했습니다. 지금 버전을 그대로 씁니다.\n\n{message}")

    def open_login(self):
        """새 콘솔에서 claude auth login 을 띄웁니다. 끝나면 위젯이 알아서 다시 연결합니다."""
        from tkinter import messagebox
        try:
            open_login_console()
        except (WidgetError, OSError) as exc:
            messagebox.showerror("다시 로그인", f"로그인 창을 열지 못했습니다.\n\n{exc}")
            return
        self.login_opened = True

    def set_interval(self, seconds):
        self.config["interval"] = max(MIN_INTERVAL, int(seconds))
        self.backoff = 0
        self.next_fetch = time.time() + self.config["interval"]
        save_config(self.config)

    def set_alpha(self, value):
        """배경(카드·원판)만 투명해집니다. 글자·막대·링은 그대로 보입니다."""
        self.config["alpha"] = max(0.0, min(1.0, float(value)))
        save_config(self.config)
        self.redraw()

    def toggle_topmost(self):
        state = bool(self.topmost_var.get())
        self.config["topmost"] = state
        self.root.attributes("-topmost", state)
        save_config(self.config)

    def set_startup(self, delay_seconds):
        from tkinter import messagebox
        try:
            if delay_seconds < 0:
                remove_startup()
                self.config["startup_delay"] = 0
                save_config(self.config)
                messagebox.showinfo("자동 시작", "해제했습니다.")
            else:
                target = install_startup(delay_seconds)
                self.config["startup_delay"] = delay_seconds
                save_config(self.config)
                wait = "즉시" if delay_seconds == 0 else f"{delay_seconds}초 후"
                messagebox.showinfo(
                    "자동 시작",
                    f"등록했습니다. 로그인 후 {wait} 실행됩니다.\n\n{target}")
        except (WidgetError, OSError) as exc:
            messagebox.showerror("자동 시작", f"실패했습니다.\n\n{exc}")
        self.startup_var.set(
            int(self.config.get("startup_delay", 0)) if startup_installed() else -1)

    def reset_position(self):
        self.config["x"] = None
        self.config["y"] = None
        self.anchor = None
        self.redraw()
        save_config(self.config)

    # -- 마우스 ---------------------------------------------------------------

    def on_sessions_row(self, event):
        if not self.sessions_rect:
            return False
        left, top, right, bottom = self.sessions_rect
        return left <= event.x_root < right and top <= event.y_root < bottom

    def on_press(self, event):
        self.sessions_press = self.sessions_click_xy = None
        if self.on_sessions_row(event):
            self.sessions_press = (event.x_root, event.y_root)
            return  # 목록을 누른 상태에서는 이동·크기 조절을 시작하지 않습니다.
        grip = self.grip
        if grip and grip[0] <= event.x <= grip[2] and grip[1] <= event.y <= grip[3]:
            if self.card_rect:                 # 원형의 상세 카드 모서리 → 카드 크기만
                cx, cy = self.card_rect[:2]
                target, scale = "card", self.card_scale()
            else:
                cx, cy = self.anchor
                target, scale = "main", self.scale()
            start = max(20.0, math.hypot(event.x_root - cx, event.y_root - cy))
            self.resize_origin = (cx, cy, start, scale, target)
            return
        self.drag_origin = (event.x_root, event.y_root) + tuple(self.anchor or (0, 0))
        self.dragged = False

    def sessions_moved(self, event):
        x, y = self.sessions_press
        return abs(event.x_root - x) + abs(event.y_root - y) >= 4

    def on_drag(self, event):
        if self.sessions_press:
            if self.sessions_moved(event):
                self.sessions_press = None  # 끌었다가 원래 자리로 돌아와도 클릭이 아닙니다.
            return
        if self.resize_origin:
            cx, cy, start, scale, target = self.resize_origin
            distance = math.hypot(event.x_root - cx, event.y_root - cy)
            if target == "card":
                self.set_card_scale(scale * distance / start, save=False)
            else:
                self.set_scale(scale * distance / start, save=False)
            return
        if not self.drag_origin:
            return
        start_x, start_y, anchor_x, anchor_y = self.drag_origin
        dx, dy = event.x_root - start_x, event.y_root - start_y
        if not self.dragged and abs(dx) + abs(dy) < 4:
            return                # 손 떨림은 클릭으로 봅니다.
        self.dragged = True
        self.anchor = (anchor_x + dx, anchor_y + dy)
        self.redraw()

    def on_release(self, event):
        if self.sessions_press:
            clicked = self.on_sessions_row(event) and not self.sessions_moved(event)
            self.sessions_press = None
            if clicked:
                if self.expanded and not self.pinned:
                    self.sessions_click_xy = (event.x_root, event.y_root)
                self.set_display_option("sessions_open", not self.config["sessions_open"])
            return
        if self.resize_origin:
            self.resize_origin = None
            self.size_var.set(int(round(self.scale() * 100)))
            self.card_size_var.set(self.card_size_value())
            save_config(self.config)
            return
        if not self.drag_origin:
            return
        self.drag_origin = None
        if self.dragged:
            self.config["x"], self.config["y"] = (int(v) for v in self.anchor)
            save_config(self.config)
        else:
            self.on_click()

    def on_click(self):
        if self.login_needed:
            self.open_login()
        elif self.design() != "classic":
            self.pinned = not self.pinned
            self.expanded = self.pinned
            self.redraw()

    def hover_tick(self):
        try:
            self.update_hover()
        finally:
            self.root.after(HOVER_POLL_MS, self.hover_tick)

    def pointer_near(self, px, py) -> bool:
        """마우스가 원 근처, 열린 카드 위, 또는 그 사이 틈에 있는지."""
        cx, cy = self.ring_center
        radius = self.ring_radius
        if self.expanded and self.card_rect:
            left, top, right, bottom = self.card_rect
            margin = 4
            if left - margin <= px <= right + margin and top - margin <= py <= bottom + margin:
                return True
            gap_left, gap_right = sorted((cx, left if left > cx else right))
            if gap_left <= px <= gap_right and cy - radius <= py <= cy + radius:
                return True
            reach = radius
        elif self.config.get("hover_open", True):
            reach = radius + int(self.config.get("hover_distance", 16))
        else:
            return False
        return math.hypot(px - cx, py - cy) <= reach

    def update_hover(self):
        """원 가까이 오면 상세 카드를 열고, 벗어나면 곧바로 닫습니다."""
        if (self.design() == "classic" or self.pinned or self.drag_origin
                or self.sessions_press or self.resize_origin or not self.ring_center):
            return
        px, py = self.root.winfo_pointerxy()
        # 화면 아래에서 목록을 접으면 카드가 포인터 아래로 이동할 수 있습니다.
        # 포인터 자체가 움직이기 전에는 이를 마우스 이탈로 보지 않습니다.
        if self.sessions_click_xy == (px, py):
            return
        self.sessions_click_xy = None
        now = time.time()
        if self.pointer_near(px, py):
            self.leave_since = None
            if not self.expanded:
                self.hover_since = self.hover_since or now
                if now - self.hover_since >= HOVER_OPEN_DELAY:
                    self.expanded = True
                    self.redraw()
        else:
            self.hover_since = None
            if self.expanded:
                self.leave_since = self.leave_since or now
                if now - self.leave_since >= HOVER_CLOSE_DELAY:
                    self.expanded = False
                    self.leave_since = None
                    self.redraw()

    # -- 데이터 -------------------------------------------------------------

    def start_session_tracking(self):
        self.request_session_summary()
        threading.Thread(target=self._session_worker, daemon=True).start()

    def request_session_summary(self):
        """숨긴 게이지도 집계 기준으로 씁니다. 작업 중 들어온 요청은 최신 것만 남깁니다."""
        request = None
        if self.config["sessions_show"]:
            key = self.config["sessions_window"]
            reset = next((r for k, _, _, r in self.all_gauges if k == key), None)
            request = (key, reset, self.config["sessions_other"])
        if request != self._session_request:
            self._session_request = request
            self.session_summary = None
        self._session_wake.set()

    def _session_worker(self):
        tracker = None
        logged = set()

        def report_once(error):
            if error and error not in logged:
                logged.add(error)
                log_error(f"세션 집계 실패:\n{error}")

        while True:
            self._session_wake.wait(60)
            self._session_wake.clear()
            request = self._session_request
            if request is None:
                continue
            key, reset, include_other = request
            try:
                if tracker is None:
                    tracker = SessionUsageTracker()
                tracker.refresh()
                report_once(tracker.last_error)
                end = datetime.now(timezone.utc)
                start = (reset or end) - timedelta(seconds=window_seconds(key))
                summary = tracker.summary(start, end, include_other=include_other, limit=None)
            except Exception:
                report_once(traceback.format_exc())
                continue
            self.root.after(0, self._session_done, request, summary)

    def _session_done(self, request, summary):
        if request == self._session_request:
            self.session_summary = summary
            self.redraw()

    def tick(self):
        if time.time() >= self.next_fetch:
            self.request_fetch()
        if (self.config.get("auto_update", True) and not self.update_busy
                and time.time() >= self.next_update_check):
            self.check_update(manual=False)
        self.auto_chat_tick()
        self.redraw()
        self.root.after(1000, self.tick)

    def request_fetch(self):
        if self.fetching:
            return
        self.fetching = True
        self.next_fetch = time.time() + self.config["interval"]
        threading.Thread(target=self.fetch_worker, daemon=True).start()

    def fetch_worker(self):
        try:
            payload = fetch_with_recovery()
        except LoginRequired as exc:
            log_error(str(exc))
            self.root.after(0, self.on_login_required)
        except RefreshPending as exc:
            log_error(str(exc))
            self.root.after(0, self.on_refresh_pending)
        except WidgetError as exc:
            self.root.after(0, self.on_failure, str(exc), False)
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                wait = retry_after_seconds(exc)
                self.root.after(0, self.on_rate_limited, wait)
            else:
                self.root.after(0, self.on_failure, f"서버 오류 {exc.code}", True)
        except urllib.error.URLError as exc:
            self.root.after(0, self.on_failure, f"네트워크에 연결하지 못했습니다: {exc.reason}", True)
        except (ValueError, OSError) as exc:
            self.root.after(0, self.on_failure, f"응답을 읽지 못했습니다: {exc}", True)
        else:
            self.root.after(0, self.on_success, payload)

    def watch_credentials(self):
        """자격증명 파일이 바뀌면(로그인·갱신 직후) 기다리지 않고 바로 다시 조회합니다."""
        last = credentials_mtime()
        while True:
            time.sleep(5)
            current = credentials_mtime()
            if current and current != last:
                if last is not None:
                    self.root.after(0, self.on_credentials_changed)
                last = current

    def on_credentials_changed(self):
        if self.login_needed or self.error:
            self.request_fetch()

    def on_success(self, payload):
        self.fetching = False
        self.backoff = 0
        self.login_needed = False
        self.login_opened = False
        self.refresh_failures = 0
        gauges = self.apply_preferences(extract_gauges(payload))
        self.request_session_summary()
        if gauges:
            self.gauges = gauges
            self.error = None
            self.updated_at = datetime.now()
        else:
            self.error = "사용량 항목을 찾지 못했습니다.\n--dump 로 응답 형식을 확인하세요."
        self.next_fetch = time.time() + self.config["interval"]
        self.redraw()

    def on_refresh_pending(self):
        """로그아웃이 확실하지 않을 때. 다시 시도만 하고, 로그인 창은 사용자가 눌러야 열립니다."""
        self.refresh_failures += 1
        if self.refresh_failures >= LOGIN_PROMPT_AFTER:
            self.login_needed = True
            self.on_failure(LOGIN_CHECK_MESSAGE, True)
        else:
            self.on_failure(REFRESH_PENDING_MESSAGE, True)

    def on_login_required(self):
        """로그아웃이 확실할 때. 로그인 창을 한 번 띄우고, 로그인되면 자동으로 이어갑니다."""
        self.fetching = False
        self.login_needed = True
        self.error = LOGIN_MESSAGE
        self.next_fetch = time.time() + LOGIN_RETRY
        if self.config.get("auto_login", True) and not self.login_opened:
            self.open_login()
        self.redraw()

    def on_rate_limited(self, wait):
        """429 는 정해진 시간만큼 확실히 쉬어야 풀립니다."""
        self.fetching = False
        self.backoff = max(wait, self.config["interval"])
        self.next_fetch = time.time() + self.backoff
        minutes = max(1, int(self.backoff // 60))
        self.error = (f"요청이 일시적으로 제한됐습니다.\n"
                      f"{minutes}분 후 자동으로 다시 시도합니다.")
        self.redraw()

    def on_failure(self, message, retry):
        self.fetching = False
        self.error = message
        if retry:
            self.backoff = min(max(self.backoff * 2, self.config["interval"]), MAX_BACKOFF)
            self.next_fetch = time.time() + self.backoff
        else:
            self.next_fetch = time.time() + MAX_BACKOFF
        self.redraw()

    # -- 그리기 -------------------------------------------------------------

    def redraw(self):
        palette = self.palette()
        area, factor = monitor_at(*(self.anchor or (0, 0)))
        if area is None:
            area = (0, 0, self.root.winfo_screenwidth(), self.root.winfo_screenheight())
        unit = self.scale() * factor           # 크기 설정 × 그 모니터의 화면 배율
        painter = Painter(palette, self.bg_alpha(), shadow=max(2, round(6 * unit)),
                          clear_text=self.config.get("clear_text"),
                          outline=self.config.get("text_outline", True))
        if self.design() == "classic":
            size, origin = self.compose_classic(painter, palette, unit, area)
        else:
            size, origin = self.compose_ring(painter, palette, unit, area)
        self.present(painter, size, origin)

    def present(self, painter, size, origin):
        """그릴 내용이 바뀌었을 때만 새로 그리고, 위치만 바뀌었으면 창만 옮깁니다."""
        width, height = size
        x, y = origin
        scene = (self.palette_name(), size, painter.bg_alpha, painter.clear_text, painter.outline,
                 painter.ops)
        moved = self.window_rect is None or self.window_rect[:2] != (x, y)
        self.window_rect = (x, y, width, height)
        if scene == self.last_scene:
            if moved:
                self.root.geometry(f"+{x}+{y}")
            return
        self.last_scene = scene
        image = painter.render(width, height)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        if self.layered:
            try:
                self.layered.show(image, x, y)
                return
            except OSError as exc:
                log_error(f"픽셀 투명 창 그리기 실패, 일반 창으로 바꿉니다: {exc}")
                self.layered = None
        # 대체 수단: 배경색 위에 합성해 일반 창에 그립니다 (투명 효과 없음).
        base = Image.new("RGBA", image.size, rgb(painter.palette["bg"]) + (255,))
        base.alpha_composite(image)
        self.photo = ImageTk.PhotoImage(base)
        self.canvas.delete("all")
        self.canvas.config(width=width, height=height)
        self.canvas.create_image(0, 0, image=self.photo, anchor="nw")

    def status_color(self, palette):
        if self.fetching:
            return palette["dim"]
        return palette["danger"] if self.error else palette["accent"]

    def compose_sessions(self, paint, x, y, width, palette, unit):
        """한도와는 별도로, 이 PC 안에서의 세션별 비중을 표시합니다."""
        def px(value):
            return round(value * unit)

        dim, fg = palette["dim"], palette["fg"]
        small, size = max(10, px(11)), max(11, px(12))
        title_font = get_font("bold", size)  # 배경이 투명해지면 보통 글씨도 굵어집니다.
        data = self.session_summary or {}
        rows = data.get("sessions") or []
        count = self.config["sessions_count"]
        if not data.get("ready") or not rows:
            message = "이 창에 이 PC 기록이 없어요" if data.get("ready") else "세션 기록 읽는 중…"
            paint.text(x, y, message, "regular", small, dim)
            y += max(small + 5, px(16))
        else:
            for row in rows[:count]:
                share = row["share"]
                number = f"{share:.0%}"
                available = width - paint.measure(number, "number", size) - px(10)
                title = ellipsize(row.get("title") or "제목 없는 세션", title_font, available)
                paint.text(x, y, title, "regular", size, fg)
                paint.text(x + width, y, number, "number", size, fg, "ra")
                y += max(size + 5, px(18))
                paint.bar(x, y, x + width, y + max(2, px(2.5)), share, palette["accent2"])
                y += max(7, px(10))
        if self.config["sessions_other"] and data.get("ready"):
            tokens = compact_tokens(data["other"]["tokens"])
            other = f"Claude 외 모델(GPT 등) · 토큰 {tokens} · 한도에 포함 안 됨"
            # 가능하면 한 줄에 넣고, 더 줄이면 읽기 어려운 크기에서는 줄을 바꿉니다.
            while small > max(10, px(10)) and paint.measure(other, "bold", small) > width:
                small -= 1
            for line in wrap_text(other, get_font("bold", small), width):
                paint.text(x, y, line, "regular", small, dim)
                y += max(small + 4, px(15))
        return y

    def compose_card(self, paint, ox, oy, width, palette, unit, rings, now=None, screen_origin=None):
        """사용량 목록 카드의 글자·막대를 (ox, oy) 에 배치하고 높이를 돌려줍니다."""
        def px(value):
            return round(value * unit)

        pad = px(16)
        inner = width - 2 * pad
        y = oy + pad
        small = max(10, px(11))
        label_size, number_size = max(11, px(13)), max(12, px(14))
        paint.text(ox + pad, y, "Claude 사용량", "bold", number_size, palette["fg"])
        paint.dot(ox + width - pad - px(4), y + px(9), px(4), self.status_color(palette))
        now = now or datetime.now(timezone.utc)
        style = self.config["pace_style"]
        fractions = [pace_fraction(k, reset, now) if style != "off" else None
                     for k, _, _, reset in self.gauges]
        if any(f is not None for f in fractions):
            y += max(number_size + 6, px(22))
            verdict, tone, detail = pace_verdict(self.gauges, fractions, now)
            size = max(11, px(12))
            ink = palette[tone]
            if tone == "warn" and palette["halo"] == "#FFFFFF" and self.bg_alpha() >= 0.85:
                ink = mix(ink, palette["fg"], 0.54)  # 밝은 배경 위 작은 경고 글씨는 진하게
            paint.text(ox + pad, y, verdict, "bold" if detail else "regular", size, ink)
            y += max(size + 4, px(16))
            if detail:
                label, suffix = detail
                detail_size = small
                while detail_size > max(9, px(10)) and paint.measure(label + suffix, "bold", detail_size) > inner:
                    detail_size -= 1
                font = get_font("bold", detail_size)
                # 작은 카드에서도 날짜가 긴 예상 시각은 글씨 대신 좌우 여백을 줄입니다.
                inset = max(3, min(pad, int((width - font.getlength(label + suffix)) / 2)))
                label = ellipsize(label, font, width - 2 * inset - font.getlength(suffix))
                paint.text(ox + inset, y, label + suffix, "regular", detail_size, mix(ink, palette["dim"], 0.5))
                y += max(detail_size + 5, px(16))
            y += px(9)
        else:
            y += px(30)

        if self.error:
            for line in wrap_text(self.error, get_font("bold", small), inner):
                paint.text(ox + pad, y, line, "regular", small, palette["danger"])
                y += max(small + 5, px(16))
            y += px(8)

        ring_keys = self.ring_keys()[:rings]
        for (key, label, percent, reset), f in zip(self.gauges, fractions):
            index = ring_keys.index(key) if key in ring_keys else 0
            color = gauge_color(palette, percent, index)
            number = palette["fg"] if percent < RING_WARN else color
            percent_text = f"{percent:.0f}%"
            available = inner - paint.measure(percent_text, "number", number_size) - px(10)
            label = ellipsize(label, get_font("bold", label_size), available)
            paint.text(ox + pad, y, label, "bold", label_size, palette["fg"])
            paint.text(ox + width - pad, y - px(1), percent_text, "number", number_size, number, "ra")
            y += max(number_size + 6, px(22))
            paint.bar(ox + pad, y, ox + width - pad, y + px(6), percent / 100.0, color, style, f)
            y += px(6) + max(2, px(3))
            remaining = format_remaining(reset)
            if remaining:
                right = f"{remaining} 후 리셋"
                if f is not None:
                    font = get_font("bold", small)
                    room = inner - font.getlength(right) - px(8)
                    for caption in pace_caption(key, f):
                        if font.getlength(caption) <= room:
                            paint.text(ox + pad, y, caption, "regular", small, palette["dim"])
                            break
                paint.text(ox + width - pad, y, right, "regular", small, palette["dim"], "ra")
                y += max(small + 5, px(16))
            y += px(13)

        if not self.gauges and not self.error:
            paint.text(ox + pad, y, "불러오는 중…", "regular", small, palette["dim"])
            y += max(small + 6, px(20))

        if screen_origin is not None:  # 높이만 재는 동안에는 클릭 영역을 바꾸지 않습니다.
            self.sessions_rect = None
        bottom_pad = pad
        if self.config["sessions_show"]:
            opened = self.config["sessions_open"]
            heading = "세션별 사용량"
            if opened:
                heading += " · " + LABELS[self.config["sessions_window"]]
            row_h = max(20, px(26))
            mid = y + row_h / 2
            span = max(8, px(10))
            paint.chevron(ox + pad + span / 2, mid, span, opened)
            paint.text(ox + pad + span + px(8), mid, heading, "bold", max(11, px(12)), palette["fg"], "lm")
            if screen_origin is not None:
                left, top = screen_origin
                top += y - oy
                self.sessions_rect = (left, top, left + width, top + row_h)
            y += row_h
            if opened:
                y = self.compose_sessions(paint, ox + pad, y, inner, palette, unit)
            else:
                bottom_pad = 5 * max(3, px(4))  # 손잡이와 클릭 영역이 겹치지 않게 합니다.

        if self.update_available:
            line = f"새 버전 {self.update_available} · 우클릭 → 설치하기"
            for part in wrap_text(line, get_font("bold", small), inner):
                paint.text(ox + pad, y, part, "bold", small, palette["accent"])
                y += max(small + 5, px(16))
        return y + bottom_pad - oy

    def add_grip(self, paint, right, bottom, palette, unit):
        """오른쪽 아래 모서리의 크기 조절 손잡이(점 세 개)."""
        step = max(3, round(4 * unit))
        radius = max(1.0, 1.1 * unit)
        for dx, dy in ((1, 3), (2, 2), (3, 1), (2, 3), (3, 2), (3, 3)):
            paint.dot(right - step * (4 - dx) - step // 2, bottom - step * (4 - dy) - step // 2,
                      radius, palette["line"] if self.bg_alpha() > 0.3 else palette["dim"])
        size = step * 5
        return (right - size, bottom - size, right, bottom)

    def compose_classic(self, paint, palette, unit, area):
        margin = round(10 * unit)
        width = round(WIDTH * unit)
        card = Painter(palette, 0)                      # 먼저 높이만 잽니다.
        now = datetime.now(timezone.utc)
        height = self.compose_card(card, 0, 0, width, palette, unit, 1, now)
        if self.anchor is None:
            self.anchor = (area[2] - width - round(24 * unit), area[1] + round(48 * unit))
        paint.card(margin, margin, margin + width, margin + height, round(12 * unit))
        x, y = (int(round(v)) for v in self.anchor)
        self.compose_card(paint, margin, margin, width, palette, unit, 1, now, (x, y))
        self.grip = self.add_grip(paint, margin + width, margin + height, palette, unit)
        self.ring_center = self.card_rect = None
        return (width + 2 * margin, height + 2 * margin), (x - margin, y - margin)

    def ring_keys(self):
        keys = list(self.config.get("ring_keys") or [])
        return keys + ["five_hour", "seven_day"][len(keys):]

    def ring_gauge(self, slot):
        """원에 그릴 항목. 고른 항목이 없으면 순서대로 대신합니다."""
        if not self.all_gauges:
            return None
        wanted = self.ring_keys()[slot]
        for gauge in self.all_gauges:
            if gauge[0] == wanted:
                return gauge
        return self.all_gauges[min(slot, len(self.all_gauges) - 1)]

    def compose_ring(self, paint, palette, unit, area):
        layout = LAYOUTS[self.design()]

        def px(value):
            return round(value * unit)

        margin = px(12)
        diameter = px(layout["diameter"])
        if self.anchor is None:
            self.anchor = (area[2] - diameter - px(24), area[1] + px(48))
        ring_x, ring_y = (int(round(v)) for v in self.anchor)

        # 상세 카드를 화면 안쪽으로 펼칠 자리를 정합니다.
        # 카드는 링과 따로 크기를 정할 수 있습니다 (모니터 배율은 같이 따릅니다).
        card_unit = unit / self.scale() * self.card_scale()
        card = None
        now = datetime.now(timezone.utc)
        style = self.config["pace_style"]
        if self.expanded:
            available = area[3] - area[1]
            while True:
                card_w = round(WIDTH * card_unit)
                card_h = self.compose_card(Painter(palette, 0), 0, 0, card_w, palette, card_unit,
                                           layout["rings"], now)
                if (card_h <= available or card_unit <= MIN_SCALE
                        or (style == "off" and not self.config["sessions_show"])):
                    break
                # 세션이 많아 화면보다 길어질 때만 임시로 축소합니다. 설정값은 그대로 둡니다.
                card_unit = max(MIN_SCALE, card_unit * available / card_h * 0.96)
            gap = px(10)
            if ring_x + diameter + gap + card_w <= area[2] or ring_x - gap - card_w < area[0]:
                card_x = ring_x + diameter + gap
            else:
                card_x = ring_x - gap - card_w
            card_y = ring_y
            if card_y + card_h > area[3]:
                card_y = max(area[1], area[3] - card_h)
            card = (card_x, card_y, card_w, card_h)

        left, top = ring_x, ring_y
        right, bottom = ring_x + diameter, ring_y + diameter
        if card:
            left, top = min(left, card[0]), min(top, card[1])
            right, bottom = max(right, card[0] + card[2]), max(bottom, card[1] + card[3])
        win_x, win_y = left - margin, top - margin
        cx, cy = ring_x - win_x + diameter / 2, ring_y - win_y + diameter / 2
        self.ring_center = (ring_x + diameter / 2, ring_y + diameter / 2)
        self.ring_radius = diameter / 2

        # 원판과 링
        paint.disc(cx, cy, diameter / 2)
        thickness = max(3, layout["thickness"] * unit)
        r_outer = diameter / 2 - px(9) - thickness / 2
        primary = self.ring_gauge(0)
        for slot in range(layout["rings"]):
            gauge = self.ring_gauge(slot)
            r_mid = r_outer - slot * (thickness + px(layout.get("gap", 0)))
            if gauge and not self.login_needed:
                f = pace_fraction(gauge[0], gauge[3], now) if style != "off" else None
                paint.ring(cx, cy, r_mid, thickness, gauge[2] / 100.0,
                           gauge_color(palette, gauge[2], slot), layout, style, f)
            else:
                paint.ring(cx, cy, r_mid, thickness, 0.0, palette["track"], layout)
        if self.error or self.fetching:
            offset = diameter / 2 * 0.72
            badge = palette["danger"] if self.error else palette["dim"]
            paint.dot(cx + offset, cy - offset, max(3, px(5.5)), palette["bg"])
            paint.dot(cx + offset, cy - offset, max(2, px(4)), badge)
        if self.update_available:      # 새 버전 알림 (왼쪽 위 점)
            offset = diameter / 2 * 0.72
            paint.dot(cx - offset, cy - offset, max(3, px(5.5)), palette["bg"])
            paint.dot(cx - offset, cy - offset, max(2, px(4)), palette["accent2"])

        # 가운데 글자
        inner = r_outer - (layout["rings"] - 1) * (thickness + px(layout.get("gap", 0)))
        if self.login_needed:
            paint.text(cx, cy - px(6), "로그인", "bold", px(17), palette["danger"], "mm")
            paint.text(cx, cy + px(16), "클릭해서 로그인", "regular", px(10), palette["dim"], "mm")
        elif primary is None:
            paint.text(cx, cy, "!" if self.error else "…", "number", px(24), palette["dim"], "mm")
        else:
            _key, label, percent, reset = primary
            big = gauge_color(palette, percent) if percent >= RING_WARN else palette["fg"]
            remaining = format_remaining(reset)
            second = self.ring_gauge(1) if layout["rings"] > 1 else None
            if second:
                # 듀얼 링: 이름 / 퍼센트 / 남은 시간 / 안쪽 링 항목 네 줄을 안쪽 원에 맞춰 넣습니다.
                edge = inner - thickness / 2 - px(2)        # 글자가 들어갈 원의 반지름

                def fits(text, kind, size, y):
                    half = math.sqrt(max(0.0, edge ** 2 - (abs(y) + size / 2) ** 2))
                    return Painter.measure(text, kind, size) <= 2 * half

                paint.text(cx, cy - px(25), label, "regular", px(10), palette["dim"], "mm")
                paint.text(cx, cy - px(6), f"{percent:.0f}%", "number", px(24), big, "mm")
                if remaining:
                    reset_text = f"{remaining} 후"
                    if not fits(reset_text, "bold", px(10), px(12)):
                        reset_text = remaining.replace(" ", "")   # 4시간59분
                    paint.text(cx, cy + px(12), reset_text, "regular", px(10),
                               palette["dim"], "mm")
                inner_text = f"{second[1]} {second[2]:.0f}%"
                if not fits(inner_text, "bold", px(9), px(26)):
                    inner_text = f"{second[2]:.0f}%"           # 좁으면 이름은 빼고
                paint.text(cx, cy + px(26), inner_text, "regular", px(9),
                           gauge_color(palette, second[2], 1), "mm")
            else:
                paint.text(cx, cy - px(21), label, "regular", px(11), palette["dim"], "mm")
                paint.text(cx, cy + px(1), f"{percent:.0f}%", "number",
                           px(28) if inner > px(40) else px(24), big, "mm")
                if remaining:
                    paint.text(cx, cy + px(22), f"{remaining} 후", "regular", px(10),
                               palette["dim"], "mm")

        # 상세 카드
        self.grip = None
        self.card_rect = self.sessions_rect = None
        if card:
            card_x0, card_y0 = card[0] - win_x, card[1] - win_y
            paint.card(card_x0, card_y0, card_x0 + card[2], card_y0 + card[3], round(14 * card_unit))
            self.compose_card(paint, card_x0, card_y0, card[2], palette, card_unit, layout["rings"],
                              now, card[:2])
            self.grip = self.add_grip(paint, card_x0 + card[2], card_y0 + card[3], palette, card_unit)
            self.card_rect = (card[0], card[1], card[0] + card[2], card[1] + card[3])

        size = (right - left + 2 * margin, bottom - top + 2 * margin)
        return size, (win_x, win_y)

    # -- 수명 ---------------------------------------------------------------

    def quit(self):
        save_config(self.config)
        self.root.destroy()

    def run(self):
        self.root.mainloop()


# ------------------------------------------------------------- 시작 프로그램

def startup_dir() -> Path:
    appdata = os.environ.get("APPDATA")
    if not appdata:
        raise WidgetError("이 기능은 윈도우에서만 동작합니다.")
    return (Path(appdata) / "Microsoft" / "Windows" / "Start Menu"
            / "Programs" / "Startup")


def startup_targets() -> list:
    folder = startup_dir()
    return [folder / f"{APP_NAME}.lnk", folder / f"{APP_NAME}.cmd"]


def python_runner() -> Path:
    """콘솔 창이 뜨지 않는 pythonw.exe 를 우선 사용합니다."""
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    return pythonw if pythonw.exists() else Path(sys.executable)


def powershell(command: str, timeout=30):
    """PowerShell 명령을 실행하고 (표준출력, 오류) 를 돌려줍니다."""
    try:
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", command],
            capture_output=True, timeout=timeout, creationflags=CREATE_NO_WINDOW,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return "", str(exc)
    return ((proc.stdout or b"").decode("utf-8", "replace").strip(),
            (proc.stderr or b"").decode("utf-8", "replace").strip())


# --- 작업 스케줄러 방식 (지연 시작을 정식으로 지원) ---------------------------

def task_exists() -> bool:
    if os.name != "nt":
        return False
    try:
        proc = subprocess.run(["schtasks", "/query", "/tn", APP_NAME],
                              capture_output=True, timeout=20,
                              creationflags=CREATE_NO_WINDOW)
        return proc.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def install_task(delay_seconds: int) -> bool:
    """로그온 시 실행되는 작업을 등록합니다. 지연 시간을 정확히 지킵니다."""
    if os.name != "nt":
        return False
    run = " ".join(f'"{part}"' for part in launch_command())
    command = ["schtasks", "/create", "/f", "/tn", APP_NAME, "/tr", run, "/sc", "onlogon"]
    if delay_seconds > 0:
        command += ["/delay", f"{delay_seconds // 60:04d}:{delay_seconds % 60:02d}"]
    try:
        proc = subprocess.run(command, capture_output=True, timeout=30,
                              creationflags=CREATE_NO_WINDOW)
    except (OSError, subprocess.SubprocessError) as exc:
        log_error(f"작업 스케줄러 등록 실패: {exc}")
        return False
    if proc.returncode != 0:
        log_error("작업 스케줄러 등록 실패: "
                  + (proc.stderr or proc.stdout or b"").decode("utf-8", "replace").strip())
        return False
    return task_exists()


def remove_task() -> bool:
    if os.name != "nt" or not task_exists():
        return False
    try:
        subprocess.run(["schtasks", "/delete", "/f", "/tn", APP_NAME],
                       capture_output=True, timeout=20, creationflags=CREATE_NO_WINDOW)
    except (OSError, subprocess.SubprocessError):
        return False
    return not task_exists()


# --- 시작 프로그램 폴더 방식 (대체 수단) --------------------------------------

def shortcut_disabled() -> bool:
    """작업 관리자에서 '사용 안 함' 으로 꺼둔 상태인지 확인합니다.

    이 상태면 같은 이름의 바로가기를 새로 만들어도 실행되지 않습니다.
    """
    if os.name != "nt":
        return False
    try:
        import winreg
    except ImportError:
        return False
    key_path = (r"Software\Microsoft\Windows\CurrentVersion\Explorer"
                r"\StartupApproved\StartupFolder")
    for name in (f"{APP_NAME}.lnk", f"{APP_NAME}.cmd"):
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as key:
                value, _kind = winreg.QueryValueEx(key, name)
        except OSError:
            continue
        # 첫 바이트가 홀수(3 등)면 비활성, 2 나 6 이면 활성입니다.
        if value and value[0] % 2 == 1:
            return True
    return False


def install_shortcut(delay_seconds: int) -> Path:
    runner, *rest = launch_command()
    folder = app_path().parent
    link, batch = startup_targets()
    link.parent.mkdir(parents=True, exist_ok=True)
    arguments = " ".join([*(f'"{part}"' for part in rest),
                          *([f"--delay {delay_seconds}"] if delay_seconds > 0 else [])])

    # WindowStyle 은 1=일반, 3=최대화, 7=최소화. 7 이면 위젯이 보이지 않습니다.
    _out, error = powershell(
        f'$s = (New-Object -ComObject WScript.Shell).CreateShortcut("{link}"); '
        f'$s.TargetPath = "{runner}"; '
        f"$s.Arguments = '{arguments}'; "
        f'$s.WorkingDirectory = "{folder}"; '
        f'$s.Description = "Claude 사용량 위젯"; '
        f'$s.WindowStyle = 1; '
        f'$s.Save()'
    )
    if link.exists():
        return link
    if error:
        log_error(f"바로가기 생성 실패, 배치 파일로 대체: {error}")
    batch.write_text(f'@echo off\r\nstart "" "{runner}" {arguments}\r\n', encoding="utf-8")
    return batch


# --- 공통 진입점 --------------------------------------------------------------

def startup_installed() -> bool:
    if task_exists():
        return True
    try:
        return any(target.exists() for target in startup_targets())
    except (OSError, WidgetError):
        return False


def install_startup(delay_seconds: int = 0):
    """작업 스케줄러를 우선 시도하고, 실패하면 시작 프로그램 폴더를 씁니다."""
    remove_startup()
    if install_task(delay_seconds):
        return f"작업 스케줄러 ({APP_NAME})"
    return install_shortcut(delay_seconds)


def remove_startup() -> list:
    removed = []
    if remove_task():
        removed.append(f"작업 스케줄러 ({APP_NAME})")
    for target in startup_targets():
        try:
            if target.exists():
                target.unlink()
                removed.append(str(target))
        except (OSError, WidgetError):
            pass
    return removed


def startup_details() -> str:
    if task_exists():
        out, _err = powershell(
            f'$t = Get-ScheduledTask -TaskName "{APP_NAME}" -ErrorAction SilentlyContinue; '
            f'if ($t) {{ "$($t.State)|$($t.Triggers[0].Delay)" }}'
        )
        parts = out.split("|") if out else []
        state = parts[0] if parts else "확인 불가"
        delay = parts[1] if len(parts) > 1 and parts[1] else "없음"
        return f"방식: 작업 스케줄러 · 상태: {state} · 지연: {delay}"

    link, batch = startup_targets()
    if batch.exists():
        note = " · 작업 관리자에서 꺼져 있음 (켜야 동작)" if shortcut_disabled() else ""
        try:
            return f"방식: 배치 파일{note}\n  내용: {batch.read_text(encoding='utf-8').strip()}"
        except OSError as exc:
            return f"방식: 배치 파일{note} (읽기 실패: {exc})"
    if not link.exists():
        return "등록되어 있지 않음"

    out, _err = powershell(
        f'$s = (New-Object -ComObject WScript.Shell).CreateShortcut("{link}"); '
        f'"$($s.TargetPath)|$($s.Arguments)|$($s.WindowStyle)"'
    )
    parts = out.split("|")
    note = " · 작업 관리자에서 꺼져 있음 (켜야 동작)" if shortcut_disabled() else ""
    if len(parts) < 3:
        return f"방식: 바로가기{note} (내용 확인 불가: {out})"
    styles = {"1": "일반", "3": "최대화", "7": "최소화 (문제 있음)"}
    return (f"방식: 바로가기{note}\n  대상: {parts[0]}\n  인자: {parts[1]}\n  "
            f"창 상태: {styles.get(parts[2].strip(), parts[2])}")



def cli_command(exe, *arguments) -> list:
    """Claude Code 실행 명령을 만듭니다.

    윈도우의 .cmd/.bat 래퍼는 CreateProcess 로 직접 실행되지 않아서
    cmd.exe 를 거쳐야 합니다. .ps1 은 실행 정책에 막히므로 쓰지 않습니다.
    """
    suffix = Path(exe).suffix.lower()
    if os.name == "nt" and suffix in (".cmd", ".bat"):
        return ["cmd", "/c", exe, *arguments]
    return [exe, *arguments]


def run_cli(exe, *arguments, timeout=60):
    """Claude Code 실행 파일을 호출하고 끝날 때까지 기다립니다."""
    # 입력을 기다리는 명령이 멈춰 있지 않도록 표준입력을 닫아 둡니다.
    return subprocess.run(cli_command(exe, *arguments), capture_output=True, text=True,
                          stdin=subprocess.DEVNULL, timeout=timeout,
                          creationflags=CREATE_NO_WINDOW)


def stop_process_tree(proc):
    """프로세스와 그 자식(cmd 래퍼, 점검 중인 MCP 서버)을 함께 끝냅니다."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True,
                           timeout=15, creationflags=CREATE_NO_WINDOW)
        else:
            proc.kill()
    except (OSError, subprocess.SubprocessError) as exc:
        log_error(f"갱신 명령 종료 실패: {exc}")


def claude_executable():
    """PATH 에 없더라도 흔한 설치 위치를 직접 확인합니다.

    .ps1 래퍼는 PowerShell 실행 정책에 막히는 일이 잦아 일부러 뒤로 미룹니다.
    """
    profile = os.environ.get("USERPROFILE") or str(Path.home())
    appdata = os.environ.get("APPDATA", "")
    guesses = [
        Path(profile) / ".local" / "bin" / "claude.exe",
        Path(appdata) / "npm" / "claude.cmd" if appdata else None,
        Path(appdata) / "npm" / "claude.exe" if appdata else None,
        Path(profile) / ".local" / "bin" / "claude",
    ]
    for guess in guesses:
        if guess and path_is_file(guess, 2.0):
            return str(guess)
    found = shutil.which("claude")
    if found and not found.lower().endswith(".ps1"):
        return found
    guesses = []
    for guess in guesses:
        if guess and path_is_file(guess, 2.0):
            return str(guess)
    return None


def find_report() -> int:
    exe = claude_executable()
    print("Claude Code CLI  :", exe or "설치되어 있지 않음", flush=True)
    if exe:
        print("버전             :", cli_version(), flush=True)
    print("Node.js          :", shutil.which("node") or "설치되어 있지 않음", flush=True)
    print("CLAUDE_CONFIG_DIR:", os.environ.get("CLAUDE_CONFIG_DIR") or "(설정 안 됨)", flush=True)

    print("자동 시작        :", "등록됨" if startup_installed() else "등록 안 됨", flush=True)
    if startup_installed():
        print("  " + startup_details(), flush=True)
    print("\n자격증명 후보 경로:", flush=True)
    found = None
    for path in local_candidates():
        exists = path_is_file(path)
        print(f"  [{'O' if exists else ' '}] {path}", flush=True)
        if exists and found is None:
            found = path

    if found is None:
        print("  … WSL 확인 중 (최대 15초)", flush=True)
        wsl_paths = wsl_candidates()
        if not wsl_paths:
            print("  (WSL 설치 없음 또는 확인 시간 초과)", flush=True)
        for path in wsl_paths:
            exists = path_is_file(path)
            print(f"  [{'O' if exists else ' '}] {path}", flush=True)
            if exists and found is None:
                found = path

    if found:
        print(f"\n사용할 파일: {found}")
        print("이제 --dump 를 실행해보세요.")
        return 0

    print("\n로그인 정보가 아직 없습니다. 다음 순서로 해결하세요:")
    if not shutil.which("node"):
        print("  0) Node.js 부터 설치: winget install OpenJS.NodeJS.LTS")
        print("     설치 후 PowerShell 창을 새로 열어야 PATH 가 적용됩니다.")
    print("  1) npm install -g @anthropic-ai/claude-code")
    print("  2) 아무 폴더에서 claude 실행 → 브라우저 로그인 → 완료 후 Ctrl+C")
    print("  3) 다시 --find 로 확인")
    return 1


def locate(node, words, path="$"):
    """찾는 단어가 키 또는 값 어디에 나타나는지 경로로 알려줍니다."""
    hits = []
    if isinstance(node, dict):
        for key, value in node.items():
            here = f"{path}.{key}"
            if any(word in str(key).lower() for word in words):
                shown = value if not isinstance(value, (dict, list)) else type(value).__name__
                hits.append((here, "키", shown))
            if isinstance(value, str) and any(word in value.lower() for word in words):
                hits.append((here, "값", value))
            hits.extend(locate(value, words, here))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            here = f"{path}[{index}]"
            if isinstance(value, str) and any(word in value.lower() for word in words):
                hits.append((here, "값", value))
            hits.extend(locate(value, words, here))
    return hits


def containers(node, words, path="$", depth=0):
    """찾는 단어를 포함하는 가장 가까운 객체를 통째로 보여줍니다."""
    results = []
    if depth > 6:
        return results
    if isinstance(node, dict):
        blob = json.dumps(node, ensure_ascii=False).lower()
        if any(word in blob for word in words):
            children = [v for v in node.values() if isinstance(v, dict)
                        and any(w in json.dumps(v, ensure_ascii=False).lower() for w in words)]
            if not children:
                results.append((path, node))
            else:
                for key, value in node.items():
                    results.extend(containers(value, words, f"{path}.{key}", depth + 1))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            results.extend(containers(value, words, f"{path}[{index}]", depth + 1))
    return results[:6]


def keys_report() -> int:
    """자격증명 파일의 구조만 보여줍니다. 토큰 값은 출력하지 않습니다."""
    try:
        path, data = read_credentials()
    except WidgetError as exc:
        print(f"오류: {exc}")
        return 1
    name, value = token_from_env()
    print("환경변수:", f"{name} 설정됨 ({len(value)}자, {value[:12]}…)" if value else "설정 안 됨")
    if value:
        print("  → Claude Code 는 파일 대신 이 값을 씁니다. 위젯도 이 값을 씁니다.")
    print(f"\n파일: {path}")
    try:
        print(f"크기: {path.stat().st_size} 바이트")
    except OSError:
        pass
    print("\n구조 (값은 가림):")
    for line in describe_structure(data):
        print("  " + line)
    token = deep_find_token(data)
    print("\n파일 내 토큰:", f"찾음 ({len(token)}자, {token[:12]}…)" if token else "찾지 못함")
    if not token and not value:
        print("\n파일의 토큰 자리가 비어 있고 환경변수도 없습니다.")
        print("터미널에서:  claude  →  /login  →  로그인 후 Ctrl+C")
        print("\n그래도 파일이 비어 있다면 Claude Code 의 알려진 저장 문제일 수 있습니다.")
        print("이 경우 아래로 토큰을 직접 발급받아 환경변수로 지정할 수 있습니다:")
        print("  claude setup-token")
        print("  setx CLAUDE_CODE_OAUTH_TOKEN \"발급받은_토큰\"")
    return 0 if (token or value) else 1


def dump() -> int:
    print(f"자격증명 경로 : {find_credentials() or '(찾지 못함)'}")
    print(f"User-Agent   : claude-code/{cli_version()}")
    try:
        payload = fetch_usage(load_token())
    except WidgetError as exc:
        print(f"\n오류: {exc}")
        return 1
    except urllib.error.HTTPError as exc:
        print(f"\nHTTP {exc.code}: {exc.read().decode('utf-8', 'replace')[:500]}")
        return 1
    except urllib.error.URLError as exc:
        print(f"\n연결 실패: {exc.reason}")
        return 1
    print("\n--- 원본 응답 ---")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    print("\n--- 해석된 항목 ---")
    print("(이름을 바꾸려면 config.json 의 labels 에 키를 추가하세요)")
    gauges = extract_gauges(payload)
    for key, label, percent, reset in gauges:
        print(f"{key:24} {label:10} {percent:5.1f}%  리셋 {reset}")

    text = json.dumps(payload, ensure_ascii=False).lower()
    print("\n--- 응답 안에 fable 관련 문자열이 있는지 ---")
    for word in ("fable", "mythos", "nimbus", "quill", "opus", "sonnet"):
        print(f"  {word:8}: {'있음' if word in text else '없음'}")

    print("\n--- 해당 문자열이 나타나는 정확한 위치 ---")
    hits = locate(payload, ("fable", "mythos", "nimbus", "quill"))
    if not hits:
        print("  (없음)")
    for path, kind, value in hits:
        print(f"  {path}  [{kind}]  = {value}")

    print("\n--- 위 위치를 감싸는 객체 (게이지로 못 잡은 이유 확인용) ---")
    for path, snippet in containers(payload, ("fable", "nimbus", "quill")):
        print(f"  {path}:")
        print("    " + json.dumps(snippet, ensure_ascii=False)[:600])
    return 0


def sessions_cli() -> int:
    """사용량 API나 설정을 읽지 않는 로컬 진단입니다."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    tracker = SessionUsageTracker()
    tracker.refresh()
    if tracker.last_error:
        print(tracker.last_error, file=sys.stderr)
        return 1
    end = datetime.now(timezone.utc)
    print(f"이 PC · {end.astimezone():%Y-%m-%d %H:%M} 기준 최근 5시간·7일 (리셋 기준 아님, 오프라인)")
    for key in ("five_hour", "seven_day"):
        start = end - timedelta(seconds=window_seconds(key))
        info = tracker.summary(start, end, limit=10)
        if key == "five_hour":
            print(f"기록 {info['files']:,}개 파일 · {info['bytes']:,}바이트 · {info['scan_seconds']:.3f}초")
        print(f"\n최근 {LABELS[key]} · Claude 상위 10개 (비중 / API 단가 추정액 / 토큰 / 제목)")
        if not info['sessions']:
            print("이 창에 이 PC 기록이 없어요")
        for row in info['sessions']:
            title = ' '.join(row['title'].split())
            title = ''.join(c for c in title if c.isprintable())
            print(f"{row['share']:7.2%}  ${row['cost']:10,.4f}  {row['tokens']:15,}  {title}")
    return 0


def update_cli(check_only=False) -> int:
    """터미널에서 업데이트를 확인하고 설치합니다 (--check-update / --update)."""
    print(f"지금 버전: {APP_VERSION}")
    print(f"받는 곳  : {update_base_url()}")
    try:
        latest = latest_version()
        print(f"최신 버전: {latest}")
        if not is_newer(latest):
            print("최신 버전입니다.")
            return 0
        if check_only:
            return 0
        version, content = fetch_verified_update()
        install_update(content)
    except (WidgetError, OSError, ValueError) as exc:
        print(f"업데이트하지 못했습니다: {exc}")
        return 1
    keep = bool(load_config().get("update_keep_backup"))
    if not FROZEN:            # 실행 중인 exe 가 아니면 .old 를 바로 정리할 수 있습니다.
        finish_update(keep)
    print(f"{version} 버전으로 바꿨습니다. 서명 확인 완료."
          + (f" 이전 파일: {backup_path()}" if keep else ""))
    print("실행 중인 위젯이 있으면 종료했다가 다시 켜 주세요.")
    return 0


def parse_delay(argv) -> int:
    if "--delay" in argv:
        position = argv.index("--delay") + 1
        if position < len(argv):
            try:
                return max(0, min(3600, int(argv[position])))
            except ValueError:
                pass
    return 0


def offer_claude_install() -> None:
    """exe 를 켰는데 Claude Code 가 없으면 설치를 안내합니다 (V12.6 까지는 bat 이 하던 일)."""
    if claude_executable():
        return
    try:
        from tkinter import Tk, messagebox
        root = Tk()
        root.withdraw()
    except Exception:
        return
    intro = ("이 위젯은 Claude Code 의 로그인 정보로 사용량을 읽습니다.\n"
             "그런데 이 PC 에 Claude Code 가 설치되어 있지 않습니다.\n\n")
    if shutil.which("winget"):
        if messagebox.askyesno("Claude 사용량 위젯", intro + "지금 설치할까요?\n"
                               "(명령 창이 열리고 winget 으로 설치합니다)"):
            subprocess.Popen(
                ["cmd", "/k", "chcp 65001 >nul & winget install --id Anthropic.ClaudeCode -e "
                 "--accept-source-agreements --accept-package-agreements & echo. & "
                 "echo 설치가 끝나면 새 명령 창에서 claude 를 입력해 로그인한 뒤 위젯을 다시 켜 주세요."],
                creationflags=CREATE_NEW_CONSOLE)
    else:
        messagebox.showinfo("Claude 사용량 위젯", intro + "PowerShell 에서 아래 명령으로 설치한 뒤 "
                            "claude 를 한 번 실행해 로그인해 주세요.\n\n"
                            "irm https://claude.ai/install.ps1 | iex")
    root.destroy()


def main() -> int:
    argv = sys.argv[1:]
    args = set(argv)
    delay = parse_delay(argv)
    if "--sessions" in args:
        return sessions_cli()
    if "--find" in args:
        return find_report()
    if "--keys" in args:
        return keys_report()
    if "--dump" in args:
        return dump()
    if "--check-update" in args or "--update" in args:
        return update_cli(check_only="--update" not in args)
    if "--install-startup" in args:
        try:
            print(f"등록했습니다: {install_startup(delay)}")
            if delay:
                print(f"로그인 후 {delay}초 뒤에 실행됩니다.")
        except (WidgetError, OSError) as exc:
            print(f"오류: {exc}")
            return 1
        return 0
    if "--remove-startup" in args:
        try:
            removed = remove_startup()
        except (WidgetError, OSError) as exc:
            print(f"오류: {exc}")
            return 1
        for target in removed:
            print(f"해제했습니다: {target}")
        if not removed:
            print("등록된 항목이 없습니다.")
        return 0
    if delay:
        time.sleep(delay)
    if Image is None:
        message = ("Pillow 가 필요합니다. 명령 프롬프트에서 아래를 실행한 뒤 다시 켜 주세요.\n\n"
                   "  python -m pip install pillow")
        log_error(message)
        print(message)
        try:
            from tkinter import messagebox
            messagebox.showerror("Claude 사용량 위젯", message)
        except Exception:
            pass
        return 1
    if FROZEN:
        offer_claude_install()
    try:
        UsageWidget(load_config()).run()
    except WidgetError as exc:
        log_error(str(exc))
        print(f"오류: {exc}")
        return 1
    except Exception:
        # pythonw 로 실행하면 콘솔이 없어 오류가 보이지 않으므로 파일에 남깁니다.
        log_error(traceback.format_exc())
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
