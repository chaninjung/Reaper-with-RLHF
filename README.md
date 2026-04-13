# REAPER + Dify: AI Mixing Assistant with RLHF

자연어로 REAPER의 EQ를 제어하고, 피드백 데이터를 수집하여 RLHF 학습에 활용하는 프로젝트

## Architecture

```
[사용자] "보컬을 따뜻하게 해줘"
    ↓
[Dify 챗봇] (localhost:80)
    ├─ LLM 노드: 자연어 → EQ 파라미터 JSON
    └─ HTTP 요청 노드
           ↓
[Bridge Server] (localhost:8000)  ← FastAPI + python-reapy
           ↓
[REAPER] EQ 실제 적용
           ↓
[사용자 피드백] 👍/👎 → RLHF 데이터 수집
```

## Quick Start

### 1. 원클릭 설치

```
setup.bat 더블클릭
```

이 스크립트가 자동으로:
- Python 가상환경 + 패키지 설치
- REAPER distant API 설정
- Dify Docker 설치 & 실행

### 2. 초기 설정 (최초 1회)

1. **REAPER 재시작** (distant API 적용)
2. **Dify 접속**: http://localhost/install → 관리자 계정 생성
3. **LLM 설정**: Settings > Model Provider > OpenAI API Key 입력
4. **워크플로우 가져오기**: Studio > 앱 만들기 > DSL 가져오기 > `dify/reaper-eq-workflow.yml` 선택

### 3. 사용

1. REAPER 실행 (프로젝트에 EQ 플러그인이 있는 트랙 준비)
2. `start-bridge.bat` 더블클릭 (Bridge Server 시작)
3. Dify 챗봇에서 자연어로 요청

## Project Structure

```
├── bridge-server/
│   ├── main.py              # FastAPI 서버 (REAPER 제어 API)
│   ├── reaper_control.py    # python-reapy 래퍼
│   └── requirements.txt
├── dify/
│   └── reaper-eq-workflow.yml  # Dify 워크플로우 (DSL import용)
├── reaper-scripts/
│   └── enable_distant_api.py   # REAPER 설정 스크립트
├── setup.bat                # 원클릭 설치
├── start-bridge.bat         # Bridge Server 실행
└── README.md
```

## API Endpoints (Bridge Server)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/tracks` | 트랙 목록 조회 |
| GET | `/eq/current?track_index=0&fx_index=0` | 현재 EQ 상태 |
| GET | `/eq/params?track_index=0&fx_index=0` | FX 파라미터 목록 |
| POST | `/eq/apply` | EQ 파라미터 적용 |
| POST | `/feedback` | 사용자 피드백 저장 |

## Requirements

- Windows 10/11
- Python 3.10+
- Docker Desktop
- REAPER (v6.0+)
- OpenAI API Key (Dify LLM 연동용)

## Roadmap

- [ ] Phase 1: 프롬프트 엔지니어링 기반 MVP (현재)
- [ ] Phase 2: 사용자 피드백 데이터 수집 (A/B 비교)
- [ ] Phase 3: DPO로 소규모 모델 파인튜닝
