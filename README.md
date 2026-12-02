# Claude 사용량 위젯

Claude Code 로그인 정보로 5시간·7일 사용률을 바탕화면에 보여주는 윈도우 위젯입니다.

## 받기
`release` 폴더의 `claude_usage_widget.py`, `클로드위젯.bat`, `사용법.txt` 를 같은 폴더에 받고
`클로드위젯.bat` 을 실행하세요. (Python, Pillow, Claude Code 로그인 필요)

## 업데이트
V12.5 부터 위젯이 12시간마다 이 저장소의 `release/version.txt` 를 확인해 새 버전을 알려줍니다.
설치는 위젯에서 직접 눌렀을 때만 하며, 배포자 서명(`claude_usage_widget.py.sig`)이 맞는 파일만 설치합니다.

서명 공개 키 (위젯 코드의 `UPDATE_SIGNERS` 와 같아야 합니다):

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEwws+tw6+asO7A0rde6efZvaFDv5l0ZtM82bCq40V2o
```

직접 확인하려면:

```
echo widget-release ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEwws+tw6+asO7A0rde6efZvaFDv5l0ZtM82bCq40V2o > allowed
ssh-keygen -Y verify -f allowed -I widget-release -n claude-usage-widget -s claude_usage_widget.py.sig < claude_usage_widget.py
```
