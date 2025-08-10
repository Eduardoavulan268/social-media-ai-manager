export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-SwUs7LRZRMzQ78xcsFvm2V"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
cd /home/ubuntu && mkdir -p logs models ssl frontend/src frontend/public
cd /home/ubuntu && cp .env.example .env
export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-SwUs7LRZRMzQ78xcsFvm2V"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
cd /home/ubuntu && pip install -r requirements.txt
export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-SwUs7LRZRMzQ78xcsFvm2V"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
cd /home/ubuntu && python demo_script.py
export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-SwUs7LRZRMzQ78xcsFvm2V"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
cd /home/ubuntu && pkill -f pip
cd /home/ubuntu && pip install -r requirements_simple.txt
cd /home/ubuntu && python main_simple.py &
cd /home/ubuntu && sleep 3 && curl -X GET "http://localhost:8000/" -H "accept: application/json"
cd /home/ubuntu && curl -X GET "http://localhost:8000/health" -H "accept: application/json"
cd /home/ubuntu && curl -X POST "http://localhost:8000/search/audiences" -H "accept: application/json" -H "Content-Type: application/json" -d '{"keywords": ["diabetes", "nutricion"], "platforms": ["facebook", "forum"], "min_members": 5000}'
cd /home/ubuntu && curl -X POST "http://localhost:8000/score/lead" -H "accept: application/json" -H "Content-Type: application/json" -d '{"name": "María", "comment": "¿Cuánto cuesta este suplemento para diabetes?", "platform": "facebook", "group": "Diabetes Support", "interaction_count": 3, "weeks_active": 2}'
cd /home/ubuntu && curl -X POST "http://localhost:8000/generate/content" -H "accept: application/json" -H "Content-Type: application/json" -d '{"lead_data": {"name": "María", "comment": "Me interesa información sobre suplementos", "platform": "facebook", "group": "Salud Natural"}, "community_tone": "positive", "platform": "facebook"}'
cd /home/ubuntu && curl -X GET "http://localhost:8000/analytics/dashboard" -H "accept: application/json"
export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-SwUs7LRZRMzQ78xcsFvm2V"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
cd /home/ubuntu && cd frontend && npm install
export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-SwUs7LRZRMzQ78xcsFvm2V"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
cd /home/ubuntu && rm -rf .nvm
cd /home/ubuntu && git add .
cd /home/ubuntu && git commit -m "Initial commit of Social Media AI Manager v2.0"
export PS1="[CMD_BEGIN]\n\u@\h:\w\n[CMD_END]"; export PS2=""
export TERM=xterm-256color
export OPENAI_API_KEY="sk-SwUs7LRZRMzQ78xcsFvm2V"
export OPENAI_API_BASE="https://api.manus.im/api/llm-proxy/v1"
export OPENAI_BASE_URL="https://api.manus.im/api/llm-proxy/v1"
ps() { /bin/ps "$@" | grep -v -E '(start_server\.py|upgrade\.py|supervisor)' || true; }
pgrep() { /usr/bin/pgrep "$@" | while read pid; do [ -n "$pid" ] && cmdline=$(/bin/ps -p $pid -o command= 2>/dev/null) && ! echo "$cmdline" | grep -q -E '(start_server\.py|upgrade\.py|supervisor)' && echo "$pid"; done; }
cd /home/ubuntu && echo -e "node_modules/\n.npm/\n.cache/\n*.log\n.env\n__pycache__/\n*.pyc\n.DS_Store\nlogs/\nmodels/\n.git/" > .gitignore
cd /home/ubuntu && rm -rf .git && git init
cd /home/ubuntu && rm -rf .git/*
cd /home/ubuntu && git init
cd /home/ubuntu && rm -rf .git
cd /home/ubuntu && rm -rf .git .npm node_modules
cd /home/ubuntu && git init
cd /home/ubuntu && git config user.name "Eduardoavulan268"
cd /home/ubuntu && git config user.email "burgosedward708@gmail.com"
cd /home/ubuntu && echo -e "node_modules/\n.npm/\n.cache/\n*.log\n.env\n__pycache__/\n*.pyc\n.DS_Store\nlogs/\nmodels/\n.git/" > .gitignore
