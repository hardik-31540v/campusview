from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

from .models import Issue, IssueStatusHistory


# ======================================================
# STUDENT: REPORT ISSUE
# ======================================================
@login_required
def report_issue(request):
    if request.method == 'POST':
        issue = Issue.objects.create(
            title=request.POST['title'],
            description=request.POST['description'],
            building=request.POST['building'],
            room=request.POST['room'],
            latitude=request.POST.get('latitude'),
            longitude=request.POST.get('longitude'),
            created_by=request.user
        )

        # Log history
        IssueStatusHistory.objects.create(
            issue=issue,
            status='Open',
            updated_by=request.user
        )

        return redirect('my_issues')

    return render(request, 'issues/report_issue.html')


# ======================================================
# STUDENT: VIEW OWN ISSUES
# ======================================================
@login_required
def my_issues(request):
    issues = Issue.objects.filter(created_by=request.user).order_by('-created_at')
    return render(request, 'issues/my_issues.html', {'issues': issues})


# ======================================================
# ADMIN: DASHBOARD (VIEW ALL ISSUES)
# ======================================================
@staff_member_required
def admin_dashboard(request):
    issues = Issue.objects.all().order_by('-created_at')
    return render(request, 'issues/admin_dashboard.html', {'issues': issues})


# ======================================================
# ADMIN: VERIFY ISSUE (PHYSICAL CHECK)
# ======================================================
@staff_member_required
def verify_issue(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    if request.method == 'POST':
        note = request.POST['verification_note']

        issue.verification_note = note
        issue.status = 'Verified'
        issue.save()

        IssueStatusHistory.objects.create(
            issue=issue,
            status='Verified',
            note=note,
            updated_by=request.user
        )

        return redirect('admin_dashboard')

    return render(request, 'issues/verify_issue.html', {'issue': issue})


# ======================================================
# ADMIN: ASSIGN TECHNICIAN
# ======================================================
@staff_member_required
def assign_technician(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    if request.method == 'POST':
        technician = request.POST['technician']

        issue.assigned_technician = technician
        issue.status = 'Assigned'
        issue.save()

        IssueStatusHistory.objects.create(
            issue=issue,
            status='Assigned',
            note=f"Assigned to technician: {technician}",
            updated_by=request.user
        )

        return redirect('admin_dashboard')

    return render(request, 'issues/assign_technician.html', {'issue': issue})


# ======================================================
# ADMIN: RESOLVE ISSUE
# ======================================================
@staff_member_required
def resolve_issue(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    issue.status = 'Resolved'
    issue.save()

    IssueStatusHistory.objects.create(
        issue=issue,
        status='Resolved',
        updated_by=request.user
    )

    return redirect('admin_dashboard')


# ======================================================
# ISSUE DETAIL + STATUS TIMELINE (STUDENT & ADMIN)
# ======================================================
@login_required
def issue_detail(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)

    # Students can view ONLY their own issues
    if not request.user.is_staff and issue.created_by != request.user:
        return redirect('my_issues')

    history = issue.history.all().order_by('timestamp')

    return render(request, 'issues/issue_detail.html', {
        'issue': issue,
        'history': history
    })
