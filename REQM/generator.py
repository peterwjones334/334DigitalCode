import json
import random
from pathlib import Path
from nlp_utils import enhance_goal
from requirements_export import export_to_csv, export_to_docx
from datetime import datetime

# Set base paths using pathlib for cross-platform support
BASE_PATH = Path(__file__).resolve().parent
DATASET_PATH = BASE_PATH / "datasets"

def load_dataset(name):
    """Load a dataset by name from the datasets folder."""
    path = DATASET_PATH / f"{name}.json"
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    with open(path, 'r') as f:
        return json.load(f)

def weighted_choice(options):
    """Select an option using weighted randomness."""
    total_weight = sum(o['weight'] for o in options)
    r = random.uniform(0, total_weight)
    upto = 0
    for o in options:
        upto += o['weight']
        if upto >= r:
            return o['desc']
    return options[-1]['desc']

def format_context(context, prefix):
    """Ensure the context is grammatically correct with no duplicate prepositions."""
    context = context.strip()
    if context.lower().startswith(prefix):
        return context
    return f"{prefix} {context}"

def grammar_cleanup(text):
    """Fix repeated prepositions and awkward constructs."""
    import re
    text = re.sub(r'\b(be able to be)\b', 'be', text)
    text = re.sub(r'\bunder under\b', 'under', text)
    text = re.sub(r'\bin in\b', 'in', text)
    text = re.sub(r'\bunder in\b', 'under', text)
    text = re.sub(r'\bunder with\b', 'under', text)
    text = re.sub(r'\bunder on\b', 'under', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def generate_requirement(sets, type="functional", domain="system"):
    context_raw = weighted_choice(sets["contexts"])

    if type == "functional":
        if domain == "business":
            goal = enhance_goal(weighted_choice(sets["business_goals"]))
            context = format_context(context_raw, "in")
            template = random.choice([
                "The business shall {goal} {context}.",
                "To meet strategic goals, the business must {goal} {context}.",
                "Operationally, the business shall {goal} {context}."
            ])
        else:
            goal = enhance_goal(weighted_choice(sets["functional_goals"]))
            context = format_context(context_raw, "in")
            template = random.choice([
                "The system shall {goal} {context}.",
                "The platform must {goal} {context}.",
                "Users must be able to {goal} {context}."
            ])
        return {
            "type": type,
            "domain": domain,
            "text": grammar_cleanup(template.format(goal=goal, context=context))
        }
    else:
        attr = weighted_choice(sets["nonfunctional_attributes"])
        context = format_context(context_raw, "under")
        template = random.choice([
            "The service must {attribute} {context}.",
            "To meet SLA targets, the platform shall {attribute} {context}.",
            "The system must be able to {attribute} {context}."
        ])
        return {
            "type": type,
            "domain": "system",
            "text": grammar_cleanup(template.format(attribute=attr, context=context))
        }

if __name__ == "__main__":
    sets = {
        "business_goals": load_dataset("business_goals"),
        "functional_goals": load_dataset("functional_goals"),
        "nonfunctional_attributes": load_dataset("nonfunctional_attributes"),
        "contexts": load_dataset("contexts")
    }

    requirements = []
    seen_texts = set()
    br_count = 1
    fr_count = 1
    nr_count = 1

def assign_id(req):
        global br_count, fr_count, nr_count
        if req['type'] == 'functional' and req['domain'] == 'business':
            req['id'] = f"BR-{br_count:03}"
            br_count += 1
        elif req['type'] == 'functional' and req['domain'] == 'system':
            req['id'] = f"FR-{fr_count:03}"
            fr_count += 1
        elif req['type'] == 'nonfunctional':
            req['id'] = f"NR-{nr_count:03}"
            nr_count += 1
        return req

def add_unique_requirement(req):
    """Add a requirement only if its text hasn't been seen before."""
    text_hash = req['text'].strip().lower()
    if text_hash not in seen_texts:
        seen_texts.add(text_hash)
        requirements.append(assign_id(req))

# Generate unique requirements
attempts = 0
while len(requirements) < 30 and attempts < 100:
    add_unique_requirement(generate_requirement(sets, type="functional", domain="business"))
    add_unique_requirement(generate_requirement(sets, type="functional", domain="system"))
    add_unique_requirement(generate_requirement(sets, type="nonfunctional"))
    attempts += 1


    # Export results
# Sort requirements: functional-business, functional-system, non-functional
sorted_requirements = sorted(requirements, key=lambda r: (
    0 if r['type'] == 'functional' and r['domain'] == 'business' else
    1 if r['type'] == 'functional' and r['domain'] == 'system' else
    2
))

    # Metadata requirement
metadata = {
        "generated_on": datetime.now().isoformat(),
        "total_requirements": len(sorted_requirements)
    }
sorted_requirements.insert(0, {
        "type": "meta",
        "domain": "system",
        "id": "META",
        "text": f"Generated on: {metadata['generated_on']} | Total: {metadata['total_requirements']}"
    })

now_str = datetime.now().strftime("%Y%m%d_%H%M%S")
export_to_csv(BASE_PATH / f"requirements_{now_str}.csv", sorted_requirements)
export_to_docx(BASE_PATH / f"requirements_{now_str}.docx", sorted_requirements)

print("✅ Requirements generated and exported.")

