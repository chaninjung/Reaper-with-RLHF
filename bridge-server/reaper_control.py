"""REAPER 제어 모듈 - python-reapy를 통해 REAPER와 통신"""

import reapy


def get_project():
    """현재 열린 REAPER 프로젝트 반환"""
    return reapy.Project()


def get_tracks():
    """모든 트랙 목록 반환"""
    project = get_project()
    tracks = []
    for i, track in enumerate(project.tracks):
        fxs = []
        for j, fx in enumerate(track.fxs):
            fxs.append({"index": j, "name": fx.name})
        tracks.append({
            "index": i,
            "name": track.name or f"Track {i + 1}",
            "volume": track.volume,
            "pan": track.pan,
            "mute": track.is_muted,
            "solo": track.is_solo,
            "fx_count": len(track.fxs),
            "fxs": fxs,
        })
    return tracks


def get_track_fx_params(track_index: int, fx_index: int):
    """특정 트랙의 FX 파라미터 목록 조회"""
    project = get_project()
    track = project.tracks[track_index]
    fx = track.fxs[fx_index]
    params = {}
    for i in range(fx.n_params):
        param = fx.params[i]
        params[param.name] = {
            "index": i,
            "value": param.real_value,
            "formatted": param.formatted,
        }
    return {"fx_name": fx.name, "params": params}


def apply_eq_params(track_index: int, fx_index: int, params: dict):
    """EQ 파라미터를 REAPER에 적용

    Args:
        track_index: 트랙 인덱스
        fx_index: FX 인덱스
        params: {"param_name_or_index": value, ...}
    """
    project = get_project()
    track = project.tracks[track_index]
    fx = track.fxs[fx_index]

    applied = {}
    for key, value in params.items():
        if isinstance(key, int) or key.isdigit():
            idx = int(key)
            fx.params[idx] = float(value)
            applied[str(idx)] = float(value)
        else:
            for i in range(fx.n_params):
                if fx.params[i].name.lower() == key.lower():
                    fx.params[i] = float(value)
                    applied[key] = float(value)
                    break

    return applied


def get_current_eq(track_index: int, fx_index: int):
    """현재 EQ 상태 조회"""
    return get_track_fx_params(track_index, fx_index)
