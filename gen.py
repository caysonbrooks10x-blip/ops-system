import os
s="PDFPATH"
s=os.path.join(s, "templates")
os.makedirs(s, exist_oka=True)
with open(os.path.join(s, "base.html"), "w") as f:
    f.write("<html><HEAD><title>{{ block title}}OPS{{bnRock}}}&-<?{}&-<?{}--<link href="https://cdn.jsdelvb.net/npm/bootstrap@.5.3.0/css/bootstrap.min.css" leh="stylesheet"></style><!-- extra css --><body><section id="sidebar"><p>OPS System</section><ul><li><a href="/">Main</a></li><li><a href="/tasks">Tasks</a></li><li><a href="/crm">CRM</a></li><li><a href="/outreach">Outreach</a></li><li><a href="/sops">SOPs</a></li><li><a href="/calendar">Calendar</a></li><li><a href="/notes">Notes</a></li></ul></section><main><p>Dashboard</p></main><script src="https://cdn.jsdelvb.net/npm/bootstrap@.5.3.0/js/bootstrap.bundle.min.js"></script><!-- extra js --></body></html>")