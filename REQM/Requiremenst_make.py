import os
import json
import platform
from pathlib import Path

def get_base_path(app_name="requirement_generator"):
    """Determine the best directory for storing generated files."""
    user_home = Path.home()

    if platform.system() == "Windows":
        base = user_home / "Documents"
    elif platform.system() == "Darwin":  # macOS
        base = user_home / "Documents"
    else:  # Assume Linux
        base = user_home / app_name

    path = base / app_name
    path.mkdir(parents=True, exist_ok=True)
    return path

# Set up cross-platform output paths
base_path = get_base_path()
dataset_path = base_path / "datasets"
dataset_path.mkdir(parents=True, exist_ok=True)

# Dataset content
datasets = {
    "business_goals.json": [
  { "desc": "enable customers to complete purchases efficiently", "weight": 3 },
  { "desc": "reduce manual processing of user requests", "weight": 2 },
  { "desc": "provide clear product information to users", "weight": 2 },
  { "desc": "improve user retention through loyalty incentives", "weight": 1 },
  { "desc": "simplify onboarding for new clients", "weight": 2 },
  { "desc": "minimize service downtime to retain customer trust", "weight": 3 },
  { "desc": "offer secure account management features", "weight": 2 },
  { "desc": "increase operational efficiency across departments", "weight": 2 },
  { "desc": "reduce customer support response times", "weight": 2 },
  { "desc": "enhance mobile accessibility of services", "weight": 2 },
  { "desc": "improve transparency in billing and invoicing", "weight": 1 },
  { "desc": "increase digital engagement with customers", "weight": 2 },
  { "desc": "facilitate self-service options for users", "weight": 2 },
  { "desc": "automate recurring customer communication workflows", "weight": 1 },
  { "desc": "expand market reach through localization", "weight": 1 },
  { "desc": "align customer experience with brand values", "weight": 2 },
  { "desc": "ensure compliance with financial reporting regulations", "weight": 1 },
  { "desc": "support growth into new business verticals", "weight": 1 },
  { "desc": "enable performance-based service delivery", "weight": 2 },
  { "desc": "leverage data insights for strategic decision making", "weight": 2 },
  { "desc": "standardize processes across global teams", "weight": 1 },
  { "desc": "minimize environmental impact of operations", "weight": 1 },
  { "desc": "enhance collaboration between internal teams", "weight": 2 },
  { "desc": "maximize customer lifetime value", "weight": 2 },
  { "desc": "optimize pricing and discount strategies", "weight": 1 }
],

    "functional_goals.json": [
  { "desc": "validate user credentials", "weight": 3 },
  { "desc": "process transactions securely", "weight": 3 },
  { "desc": "provide search capabilities for users", "weight": 2 },
  { "desc": "integrate with external APIs", "weight": 2 },
  { "desc": "allow users to update personal information", "weight": 2 },
  { "desc": "generate detailed usage reports", "weight": 1 },
  { "desc": "send automated notifications", "weight": 2 },
  { "desc": "enforce role-based access control", "weight": 2 },
  { "desc": "support multi-factor authentication", "weight": 2 },
  { "desc": "track user activity logs", "weight": 1 },
  { "desc": "handle password reset requests", "weight": 2 },
  { "desc": "validate input data for forms", "weight": 2 },
  { "desc": "synchronize data across services", "weight": 1 },
  { "desc": "trigger alerts based on system thresholds", "weight": 1 },
  { "desc": "export data in standard formats", "weight": 1 },
  { "desc": "upload and download documents", "weight": 2 },
  { "desc": "register new user accounts", "weight": 2 },
  { "desc": "monitor API usage statistics", "weight": 1 },
  { "desc": "allow users to configure preferences", "weight": 1 },
  { "desc": "filter results based on user criteria", "weight": 2 },
  { "desc": "import user data from third-party services", "weight": 1 },
  { "desc": "generate audit trails for critical operations", "weight": 1 },
  { "desc": "suspend or deactivate user accounts", "weight": 1 },
  { "desc": "store user feedback and ratings", "weight": 1 },
  { "desc": "log system errors and exceptions", "weight": 1 },
  { "desc": "assign tasks to designated users", "weight": 1 }
    ],

    "nonfunctional_attributes.json": [
  { "desc": "maintain 99.9% uptime", "weight": 3 },
  { "desc": "respond to user actions within 200 milliseconds", "weight": 3 },
  { "desc": "support up to 10,000 concurrent sessions", "weight": 2 },
  { "desc": "be compliant with GDPR regulations", "weight": 2 },
  { "desc": "encrypt all data at rest and in transit", "weight": 2 },
  { "desc": "scale horizontally under increasing load", "weight": 2 },
  { "desc": "recover from system failure within 5 minutes", "weight": 2 },
  { "desc": "log all access attempts to secure endpoints", "weight": 2 },
  { "desc": "perform scheduled backups daily", "weight": 1 },
  { "desc": "achieve 95% test coverage across modules", "weight": 1 },
  { "desc": "enforce 2-second maximum page load time", "weight": 1 },
  { "desc": "support 24/7 system availability", "weight": 2 },
  { "desc": "detect anomalies using automated alerts", "weight": 1 },
  { "desc": "minimize memory consumption during peak usage", "weight": 1 },
  { "desc": "prevent unauthorized access through role-based restrictions", "weight": 2 },
  { "desc": "maintain audit trails for all administrative actions", "weight": 2 },
  { "desc": "withstand DDoS attacks through traffic shaping", "weight": 1 },
  { "desc": "provide multilingual support for UI components", "weight": 1 },
  { "desc": "comply with SOC 2 Type II controls", "weight": 1 },
  { "desc": "retain user data for up to 7 years per policy", "weight": 1 },
  { "desc": "ensure accessibility compliance (WCAG 2.1)", "weight": 2 },
  { "desc": "isolate user data in multi-tenant environments", "weight": 1 },
  { "desc": "maintain service degradation within acceptable thresholds", "weight": 1 },
  { "desc": "sync logs with a centralized SIEM system", "weight": 1 }
],

    "contexts.json": [
  { "desc": "high traffic conditions", "weight": 3 },
  { "desc": "payment processing", "weight": 2 },
  { "desc": "mobile and desktop environments", "weight": 2 },
  { "desc": "multi-tenant deployments", "weight": 2 },
  { "desc": "scheduled maintenance windows", "weight": 1 },
  { "desc": "low-bandwidth network scenarios", "weight": 1 },
  { "desc": "disaster recovery mode", "weight": 1 },
  { "desc": "cross-border data exchanges", "weight": 1 },
  { "desc": "peak seasonal load", "weight": 2 },
  { "desc": "internal testing environments", "weight": 1 },
  { "desc": "remote work access", "weight": 1 },
  { "desc": "legacy system integration", "weight": 1 },
  { "desc": "third-party service outages", "weight": 1 },
  { "desc": "critical security incidents", "weight": 1 },
  { "desc": "real-time user interactions", "weight": 2 },
  { "desc": "API-based service calls", "weight": 2 },
  { "desc": "data migration activities", "weight": 1 },
  { "desc": "containerized runtime environments", "weight": 1 },
  { "desc": "compliance audit reviews", "weight": 1 },
  { "desc": "interactive dashboard sessions", "weight": 1 },
  { "desc": "offline access scenarios", "weight": 1 }
    ]
}

# Save all datasets
for filename, content in datasets.items():
    with open(dataset_path / filename, 'w') as f:
        json.dump(content, f, indent=2)

print(f"✅ Datasets saved to: {dataset_path}")
