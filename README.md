# Claude 사용량 위젯

Claude Code 로그인 정보로 5시간·7일 사용률을 바탕화면에 보여주는 윈도우 위젯입니다.

## 받기
**추천:** `release` 폴더의 [`ClaudeUsageWidget.exe`](release/ClaudeUsageWidget.exe) 하나만 받아 실행하세요. 파이썬이 필요 없습니다.
처음 실행할 때 "Windows의 PC 보호" 창이 뜨면 **추가 정보 → 실행** 을 누르세요. (Claude Code 로그인 필요)

예전 방식: `claude_usage_widget.py`, `클로드위젯.bat`, `사용법.txt` 를 같은 폴더에 받고 `클로드위젯.bat` 실행 (Python, Pillow 필요).

설명서: [`release/설명서.pdf`](release/설명서.pdf) — 위젯에서는 우클릭 → 설명서 열기.

## 업데이트
V12.5 부터 위젯이 12시간마다 이 저장소의 `release/version.txt` 를 확인해 새 버전을 알려줍니다.
설치는 위젯에서 직접 눌렀을 때만 하며, 배포자 서명이 맞는 파일만 설치합니다.
V12.7 이상은 서명된 `manifest.txt`(버전 + 파일별 SHA-256)로, V12.5·12.6 은 `claude_usage_widget.py.sig` 로 확인합니다.

서명 공개 키 (위젯 코드의 `UPDATE_SIGNERS` 와 같아야 합니다):

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEwws+tw6+asO7A0rde6efZvaFDv5l0ZtM82bCq40V2o
```

직접 확인하려면:

```
echo widget-release ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEwws+tw6+asO7A0rde6efZvaFDv5l0ZtM82bCq40V2o > allowed
ssh-keygen -Y verify -f allowed -I widget-release -n claude-usage-widget -s claude_usage_widget.py.sig < claude_usage_widget.py
```
