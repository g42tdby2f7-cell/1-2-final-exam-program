set -e
D=${1:-/tmp/sup_out}
cd "$(dirname "$0")"
python3 build.py $D
node pdf.js $D
python3 stamp.py $D/raw_sup_ws_dark.pdf $D/info_sup_worksheet_dark.pdf '보충 학습지' dark
python3 stamp.py $D/raw_sup_ws_light.pdf $D/info_sup_worksheet_light.pdf '보충 학습지' light
python3 stamp.py $D/raw_sup_ans_dark.pdf $D/info_sup_answers_dark.pdf '보충 학습지 답지' dark
python3 stamp.py $D/raw_sup_ans_light.pdf $D/info_sup_answers_light.pdf '보충 학습지 답지' light
