"""REAPER Bridge Server - Dify와 REAPER를 연결하는 FastAPI 서버"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

import reaper_control

app = FastAPI(
    title="REAPER Bridge Server",
    description="Dify 워크플로우에서 REAPER를 제어하기 위한 API",
    version="0.1.0",
)


class EQApplyRequest(BaseModel):
    track_index: int = 0
    fx_index: int = 0
    params: dict  # {"Frequency": 250, "Gain": 3.0, "Q": 1.2}


class EQApplyResponse(BaseModel):
    success: bool
    applied: dict
    message: str


@app.get("/")
def root():
    return {"status": "ok", "service": "REAPER Bridge Server"}


@app.get("/tracks")
def get_tracks():
    """모든 트랙 목록 조회"""
    try:
        tracks = reaper_control.get_tracks()
        return {"tracks": tracks}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"REAPER 연결 실패: {e}")


@app.get("/eq/current")
def get_current_eq(track_index: int = 0, fx_index: int = 0):
    """현재 EQ 상태 조회"""
    try:
        eq_state = reaper_control.get_current_eq(track_index, fx_index)
        return eq_state
    except IndexError:
        raise HTTPException(status_code=404, detail="트랙 또는 FX를 찾을 수 없음")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"REAPER 연결 실패: {e}")


@app.get("/eq/params")
def get_fx_params(track_index: int = 0, fx_index: int = 0):
    """특정 FX의 파라미터 목록 조회"""
    try:
        params = reaper_control.get_track_fx_params(track_index, fx_index)
        return params
    except IndexError:
        raise HTTPException(status_code=404, detail="트랙 또는 FX를 찾을 수 없음")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"REAPER 연결 실패: {e}")


@app.post("/eq/apply", response_model=EQApplyResponse)
def apply_eq(request: EQApplyRequest):
    """EQ 파라미터를 REAPER에 적용 (Dify에서 호출)"""
    try:
        applied = reaper_control.apply_eq_params(
            request.track_index,
            request.fx_index,
            request.params,
        )
        return EQApplyResponse(
            success=True,
            applied=applied,
            message=f"Track {request.track_index}의 FX {request.fx_index}에 EQ 적용 완료",
        )
    except IndexError:
        raise HTTPException(status_code=404, detail="트랙 또는 FX를 찾을 수 없음")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"EQ 적용 실패: {e}")


@app.post("/feedback")
def save_feedback(data: dict):
    """사용자 피드백 저장 (향후 RLHF 데이터 수집용)"""
    import json
    from datetime import datetime
    from pathlib import Path

    feedback_dir = Path("feedback_data")
    feedback_dir.mkdir(exist_ok=True)

    entry = {
        "timestamp": datetime.now().isoformat(),
        **data,
    }

    filepath = feedback_dir / "feedback_log.jsonl"
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    return {"success": True, "message": "피드백 저장 완료"}
