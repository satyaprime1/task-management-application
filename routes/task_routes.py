from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from datetime import datetime

from extensions import db
from models.task import Task

task = Blueprint("task", __name__)


@task.route("/dashboard")
@login_required
def dashboard():

    search = request.args.get("search", "").strip()
    status = request.args.get("status", "").strip()
    priority = request.args.get("priority", "").strip()

    query = Task.query.filter_by(
        user_id=current_user.id
    )

    # Search
    if search:
        query = query.filter(
            Task.title.ilike(f"%{search}%")
        )

    # Status filter
    if status:
        query = query.filter(
            Task.status == status
        )

    # Priority filter
    if priority:
        query = query.filter(
            Task.priority == priority
        )

    tasks = query.order_by(
        Task.created_at.desc()
    ).all()

    # Statistics
    all_tasks = Task.query.filter_by(
        user_id=current_user.id
    ).all()

    total = len(all_tasks)

    completed = sum(
        1 for t in all_tasks
        if t.status == "Completed"
    )

    pending = sum(
        1 for t in all_tasks
        if t.status == "Pending"
    )

    in_progress = sum(
        1 for t in all_tasks
        if t.status == "In Progress"
    )

    return render_template(
        "dashboard.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending,
        in_progress=in_progress,
        search=search,
        status=status,
        priority=priority
    )


@task.route("/tasks/add", methods=["GET", "POST"])
@login_required
def add_task():

    if request.method == "POST":

        title = request.form["title"].strip()
        description = request.form.get(
            "description", ""
        ).strip()

        priority = request.form.get(
            "priority", "Medium"
        )

        due_date = request.form.get(
            "due_date", ""
        )

        # Validate title
        if not title:
            flash("Task title is required.")
            return redirect(
                url_for("task.add_task")
            )

        # Convert date
        if due_date:

            try:

                due_date = datetime.strptime(
                    due_date,
                    "%Y-%m-%d"
                ).date()

            except ValueError:

                flash("Invalid due date.")
                return redirect(
                    url_for("task.add_task")
                )

        else:

            due_date = None

        new_task = Task(
            title=title,
            description=description,
            priority=priority,
            status="Pending",
            due_date=due_date,
            user_id=current_user.id
        )

        db.session.add(new_task)
        db.session.commit()

        flash("Task created successfully!")

        return redirect(
            url_for("task.dashboard")
        )

    return render_template(
        "add_task.html"
    )


@task.route(
    "/tasks/<int:task_id>/edit",
    methods=["GET", "POST"]
)
@login_required
def edit_task(task_id):

    current_task = Task.query.filter_by(
        id=task_id,
        user_id=current_user.id
    ).first_or_404()

    if request.method == "POST":

        title = request.form["title"].strip()

        description = request.form.get(
            "description", ""
        ).strip()

        priority = request.form.get(
            "priority", "Medium"
        )

        due_date = request.form.get(
            "due_date", ""
        )

        if not title:

            flash("Task title is required.")

            return redirect(
                url_for(
                    "task.edit_task",
                    task_id=task_id
                )
            )

        if due_date:

            try:

                due_date = datetime.strptime(
                    due_date,
                    "%Y-%m-%d"
                ).date()

            except ValueError:

                flash("Invalid due date.")

                return redirect(
                    url_for(
                        "task.edit_task",
                        task_id=task_id
                    )
                )

        else:

            due_date = None

        current_task.title = title
        current_task.description = description
        current_task.priority = priority
        current_task.due_date = due_date

        db.session.commit()

        flash("Task updated successfully!")

        return redirect(
            url_for("task.dashboard")
        )

    return render_template(
        "edit_task.html",
        task=current_task
    )


@task.route(
    "/tasks/<int:task_id>/delete",
    methods=["POST"]
)
@login_required
def delete_task(task_id):

    current_task = Task.query.filter_by(
        id=task_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(current_task)
    db.session.commit()

    flash("Task deleted successfully!")

    return redirect(
        url_for("task.dashboard")
    )


@task.route(
    "/tasks/<int:task_id>/complete",
    methods=["POST"]
)
@login_required
def complete_task(task_id):

    current_task = Task.query.filter_by(
        id=task_id,
        user_id=current_user.id
    ).first_or_404()

    current_task.status = "Completed"

    db.session.commit()

    flash("Task marked as completed!")

    return redirect(
        url_for("task.dashboard")
    )