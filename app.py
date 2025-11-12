import json
from flask import Flask, render_template, jsonify, abort

app = Flask(__name__)

# 1. 시작할 때 JSON 데이터 불러오기
def load_data():
    """project_data.json 파일을 읽어와 딕셔너리로 반환합니다."""
    try:
        with open('project_data.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        # 파일이 없으면 서버가 시작되지 않도록 중단시킵니다.
        raise IOError("project_data.json 파일을 찾을 수 없습니다.")
    except json.JSONDecodeError:
        # JSON 형식이 잘못되었을 경우 중단시킵니다.
        raise ValueError("project_data.json 파일의 형식이 올바르지 않습니다.")

# 프로그램 실행 시 데이터를 로드합니다.
PROJECT_DATA = load_data()


# 2. API 라우트 (JSON 반환)
# ----------------------------------
@app.route('/api/main')
def api_main():
    return jsonify(PROJECT_DATA.get('main'))

@app.route('/api/subject')
def api_subject():
    return jsonify(PROJECT_DATA.get('subject'))

@app.route('/api/rationale')
def api_rationale():
    return jsonify(PROJECT_DATA.get('rationale'))

@app.route('/api/features')
def api_features():
    # features는 리스트 형태일 수 있으므로 .get()으로 전체를 가져옵니다.
    return jsonify(PROJECT_DATA.get('features'))

@app.route('/api/environment')
def api_environment():
    return jsonify(PROJECT_DATA.get('environment'))

@app.route('/api/team')
def api_team():
    return jsonify(PROJECT_DATA.get('team'))


# 3. 웹페이지 라우트 (HTML 렌더링)
# ----------------------------------
@app.route('/')
@app.route('/main')
def page_main():
    # 'main' 키로 데이터를 가져와서 main.html 템플릿에 전달
    data = PROJECT_DATA.get('main')
    return render_template('main.html', data=data)

@app.route('/subject')
def page_subject():
    data = PROJECT_DATA.get('subject')
    return render_template('subject.html', data=data)

@app.route('/rationale')
def page_rationale():
    data = PROJECT_DATA.get('rationale')
    return render_template('rationale.html', data=data)

@app.route('/features')
def page_features():
    # features는 리스트이므로 'features'라는 이름으로 전달
    features_list = PROJECT_DATA.get('features')
    return render_template('features.html', features=features_list)

@app.route('/environment')
def page_environment():
    data = PROJECT_DATA.get('environment')
    return render_template('environment.html', data=data)

@app.route('/team')
def page_team():
    team_list = PROJECT_DATA.get('team')
    return render_template('team.html', team=team_list)


# 4. 서버 실행
# ----------------------------------
if __name__ == '__main__':
    # host='0.0.0.0'은 도커 컨테이너 내부에서 실행 시
    # 외부(로컬 PC)에서의 접속을 허용하기 위해 필요합니다.
    app.run(debug=True, host='0.0.0.0', port=5000)