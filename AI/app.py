from flask import Flask, render_template_string, request

app = Flask(__name__)

# Improved Means-End Analysis Planner

def means_end_planner(goals, actions):
    plan = []
    current_state = set()

    for goal in goals:
        if goal not in current_state:
            if goal in actions:
                plan.append(actions[goal])
                current_state.add(goal)
    return plan

# Modern UI Template (Bootstrap)
html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Task Planner</title>

    <!-- Bootstrap -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

    <style>
        body {
            background: linear-gradient(to right, #667eea, #764ba2);
            color: white;
        }
        .card {
            border-radius: 15px;
        }
        textarea {
            height: 120px;
        }
    </style>
</head>
<body>

<div class="container mt-5">
    <div class="text-center mb-4">
        <h1>🤖 AI Planner for Daily Task Scheduling</h1>
        <p>Using Means-End Analysis</p>
    </div>

    <div class="card p-4 shadow">
        <form method="POST">

            <div class="mb-3">
                <label class="form-label">Enter Goals (comma separated)</label>
                <input type="text" name="goals" class="form-control" placeholder="study, exercise, coding" required>
            </div>

            <div class="mb-3">
                <label class="form-label">Enter Actions (format: goal:action)</label>
                <textarea name="actions" class="form-control" placeholder="study:open book, exercise:go gym" required></textarea>
            </div>

            <div class="text-center">
                <button type="submit" class="btn btn-success px-4">Generate Plan</button>
            </div>

        </form>
    </div>

    {% if plan %}
    <div class="card mt-4 p-4 shadow">
        <h3 class="text-dark">✅ Generated Task Plan</h3>
        <ul class="list-group mt-3">
            {% for step in plan %}
            <li class="list-group-item">{{ step }}</li>
            {% endfor %}
        </ul>
    </div>
    {% endif %}

</div>

</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    plan = None

    if request.method == 'POST':
        goals_input = request.form['goals']
        actions_input = request.form['actions']

        goals = [g.strip() for g in goals_input.split(',')]

        actions = {}
        for item in actions_input.split(','):
            if ':' in item:
                goal, action = item.split(':')
                actions[goal.strip()] = action.strip()

        plan = means_end_planner(goals, actions)

    return render_template_string(html_template, plan=plan)

if __name__ == '__main__':
    app.run(debug=True)
