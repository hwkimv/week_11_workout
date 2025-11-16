# app.py
# ---------------------------------------------------------
# Flask 기반 단일 웹 애플리케이션
# JSON 파일을 읽어서 웹 페이지 + API 형태로 제공
# ---------------------------------------------------------

from flask import Flask, jsonify, render_template
import json
import os

# Flask 앱 생성
app = Flask(__name__)

# 한글 JSON 응답이 깨지지 않게 설정
app.json.ensure_ascii = False

# 현재 파일(app.py)이 위치한 디렉터리 절대 경로
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# data 폴더 위치 (JSON 파일 저장 장소)
DATA_DIR = os.path.join(BASE_DIR, "data")


# ---------------------------------------------------------
# JSON 읽는 함수 (공통 유틸)
# ---------------------------------------------------------
def load_json(name: str):
    """
    data/<name>.json 파일을 읽어서 파이썬 dict로 반환하는 함수.
    모든 페이지와 API는 이 함수를 통해 데이터를 읽는다.
    """
    path = os.path.join(DATA_DIR, f"{name}.json")  # JSON 파일 경로 생성
    with open(path, "r", encoding="utf-8") as f:   # UTF-8로 열기 (한글 깨짐 방지)
        return json.load(f)                        # dict 형태로 반환


# ---------------------------------------------------------
# HTML 페이지 라우트 (Jinja 템플릿 렌더링)
# ---------------------------------------------------------

@app.get("/")
@app.get("/main")
def main_page():
    """메인 페이지"""
    data = load_json("main")  # JSON 데이터 로드
    return render_template("main.html", data=data)


@app.get("/subject")
def subject_page():
    """작품주제 페이지"""
    data = load_json("subject")
    return render_template("subject.html", data=data)


@app.get("/rationale")
def rationale_page():
    """실용적 근거 페이지"""
    data = load_json("rationale")
    return render_template("rationale.html", data=data)


@app.get("/features")
def features_page():
    """핵심기능 페이지"""
    data = load_json("features")
    return render_template("features.html", data=data)


@app.get("/environment")
def environment_page():
    """구현환경 페이지"""
    data = load_json("environment")
    return render_template("environment.html", data=data)


@app.get("/team")
def team_page():
    """팀 구성 페이지"""
    data = load_json("team")
    return render_template("team.html", data=data)


# ---------------------------------------------------------
# API 라우트 (JSON 데이터 그대로 리턴)
# ---------------------------------------------------------

@app.get("/api/main")
def main_api():
    """메인 페이지 API"""
    return jsonify(load_json("main"))


@app.get("/api/subject")
def subject_api():
    """작품주제 API"""
    return jsonify(load_json("subject"))


@app.get("/api/rationale")
def rationale_api():
    """실용적 근거 API"""
    return jsonify(load_json("rationale"))


@app.get("/api/features")
def features_api():
    """핵심기능 API"""
    return jsonify(load_json("features"))


@app.get("/api/environment")
def environment_api():
    """구현환경 API"""
    return jsonify(load_json("environment"))


@app.get("/api/team")
def team_api():
    """팀 구성 API"""
    return jsonify(load_json("team"))


# ---------------------------------------------------------
# 헬스체크(서버 동작 확인용)
# ---------------------------------------------------------
@app.get("/api/health")
def health():
    """서버 정상 동작 여부 확인"""
    return {"status": "ok"}


# ---------------------------------------------------------
# Flask 실행 (개발 모드)
# ---------------------------------------------------------
if __name__ == "__main__":
    # host="0.0.0.0" → 컨테이너 외부 접근 허용
    # port=80 → ECS 배포 시 80번 포트로 서비스
    app.run(host="0.0.0.0", port=80, debug=True)
