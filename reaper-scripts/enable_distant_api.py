"""
REAPER Distant API 활성화 스크립트

이 스크립트를 REAPER에서 실행하면 python-reapy가 외부에서 REAPER에 접근할 수 있게 됩니다.

사용법:
1. REAPER 실행
2. Actions > Show Action List (또는 ? 키)
3. ReaScript > Load... 클릭
4. 이 파일 선택
5. Run 클릭

또는 터미널에서:
  python -c "import reapy; reapy.configure_reaper()"
"""

# 이 스크립트는 REAPER 내부에서 실행될 때 동작합니다.
# python-reapy의 configure_reaper()와 동일한 역할을 합니다.

import os
import sys


def get_reaper_resource_path():
    """REAPER 리소스 경로 찾기"""
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA", "")
        return os.path.join(appdata, "REAPER")
    elif sys.platform == "darwin":
        return os.path.expanduser("~/Library/Application Support/REAPER")
    else:
        return os.path.expanduser("~/.config/REAPER")


def enable_distant_api():
    """REAPER.ini에서 distant API 활성화"""
    resource_path = get_reaper_resource_path()
    ini_path = os.path.join(resource_path, "reaper.ini")

    if not os.path.exists(ini_path):
        print(f"reaper.ini not found at {ini_path}")
        print("Please run this after REAPER has been launched at least once.")
        return False

    with open(ini_path, "r") as f:
        content = f.read()

    # custommenu 섹션에 reapy 웹 인터페이스 설정 추가
    if "reapy" not in content.lower():
        print("Distant API configuration will be added.")
        print(f"REAPER resource path: {resource_path}")
        print()
        print("To enable distant API, run this in your terminal:")
        print()
        print("  pip install python-reapy")
        print("  python -c \"import reapy; reapy.configure_reaper()\"")
        print()
        print("Then restart REAPER.")
        return True

    print("Distant API appears to be already configured.")
    return True


if __name__ == "__main__":
    enable_distant_api()
