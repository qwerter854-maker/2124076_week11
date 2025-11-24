from flask import Flask, render_template, jsonify

app = Flask(__name__)



main_data = {
    "project_title": "시각 장애인 어플",
    "summary": "본 저장소는 캡스톤 프로젝트 단일 소개 페이지와 API를 제공합니다."
}

subject_data = {
    "title": "시각 장애인 어플",
    "summary": "기존 따로 흩어져 있던 시각 장애인 어플 기능과 없던 기능들을 한번에 통합시킨 어플"
}

rationale_data = {
    "problem": "시각 장애인들은 평소 보호자에 의지하거나 혼자서 하기 힘든 것들을 보조하기 위함",
    "evidence": "기존 어플들 기능중에서 네이버 실시간 도보 네비게이션,  영상통화로 도움을 받을 수 있는 be my eyes와 같은 기능이 따로 있고 그외의 기능을 가진 어플들이 있어도 시각장애인은 그 기능들을 사용하기 위해 따로 어플들을 켜서 사용해야함에 있어서 불편함을 느낌",
    "value": "현재 시각 장애인 어플중에서 기능이 많은 어플이 없다시피 하며 여러개의 기능을 하나의 어플로 통합하여 사용자가 편하게 사용할 수 있게끔 정부의 지원비 가능성도 있음"
}

features_data = {
    "items": [
        "도보 네비게이션 기능",
        "고지서 AI 요약기능",
        "손 감각 훈련 기능",
        "화폐/바코드 인식 기능",
        "의상 색상 코디 리더기능",
        "보호자 페이지 기능"
    ]
}

environment_data = {
    "frontend": "Kotlin,YOLOv8,UI",
    "backend": "API, Firebase",
    "runtime": "Android OS, 외부 api 서버 , Firebase 서버",
    "deploy": "Firebase Cloud"
}

team_data = [
    {"name": "탁재현", "role": "프론트엔드,API"},
    {"name": "고유찬", "role": "백엔드"},
    {"name": "김민준", "role": "백엔드"}
]




@app.route("/")
def main_page():
    return render_template("main.html", team=team_data)


@app.route("/subject")
def subject_page():
    return render_template("subject.html")


@app.route("/rationale")
def rationale_page():
    return render_template("rationale.html")


@app.route("/features")
def features_page():
    return render_template("features.html")


@app.route("/environment")
def environment_page():
    return render_template("environment.html")


@app.route("/team")
def team_page():
    return render_template("team.html", team=team_data)




@app.route("/api/main")
def api_main():
    return jsonify(main_data)


@app.route("/api/subject")
def api_subject():
    return jsonify(subject_data)


@app.route("/api/rationale")
def api_rationale():
    return jsonify(rationale_data)


@app.route("/api/features")
def api_features():
    return jsonify(features_data)


@app.route("/api/environment")
def api_environment():
    return jsonify(environment_data)


@app.route("/api/team")
def api_team():
    return jsonify(team_data)


if __name__ == "__main__":
   
    app.run(host="0.0.0.0", port=5000)
