from flask import Flask, request, jsonify
import yt_dlp
import sys

app = Flask(__name__)

@app.route('/formats')
def formats() -> str:
    if not request.args.get('v'):
        return jsonify({'success': False, 'error': 'no video id provided'})
    try:
        video = request.args.get('v')
        ydl_opts = {
            'quiet': True,
            'forcejson': True,
            'dump': True
        }
        url = 'https://www.youtube.com/watch?v=' + video
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=False)
            return jsonify({'success': True, 'formats': info_dict.get('formats', [])}) 
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__' and '--local' in sys.argv:
    app.run(debug=True, port=5050)
