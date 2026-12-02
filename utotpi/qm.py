import random

# --- Datasets ---

descriptions = [
    "black-and-white film aesthetic (1.1)",
    "color-saturated 1960s sci-fi tone (1.0)",
    "washed-out dystopian future setting (1.0)",
    "claustrophobic underground environment (1.1)",
    "industrial horror atmosphere (1.0)",
    "hospital corridor with flickering lights (0.9)",
    "psychic chaos and telekinetic destruction (1.2)",
    "cosmic beam striking the Earth (1.3)",
]

characters = [
    {
        "name": "Professor Bernard Quatermass",
        "description": "a stern British scientist in a trench coat (1.3)",
    },
    {
        "name": "Dr. Roney",
        "description": "a rugged archaeologist with Martian dust on his hands (1.2)",
    },
    {
        "name": "Barbara Judd",
        "description": "a thoughtful researcher witnessing a psychic event (1.2)",
    },
    {
        "name": "Mutated Astronaut",
        "description": "a grotesque humanoid warped by alien infection (1.4)",
    },
    {
        "name": "Government Official",
        "description": "a cold-eyed bureaucrat under alien influence (1.1)",
    },
    {
        "name": "Young Cult Follower",
        "description": "a trance-like youth standing in ley-line glow (1.3)",
    },
    {
        "name": "Military Officer",
        "description": "a frightened soldier facing the unknown (1.2)",
    }
]

locations = [
    "London streets in panic (1.1)",
    "a crashed spacecraft in ruins (1.2)",
    "a secret government lab (1.1)",
    "a windswept moor with ancient stones (1.0)",
    "a retro-futuristic research facility (1.1)",
    "a tunnel filled with psychic noise (1.2)",
    "a field lit by alien fire (1.3)",
    "a decaying observatory at night (1.0)",
]

# --- Prompt Generator ---

def generate_prompt(character, description, location):
    return (
        f"{character['description']}, {location}, {description}, "
        "cinematic lighting, film still, horror (1.0), sci-fi (1.0), 1950s (1.0), dramatic shadows (0.9), "
        "grainy texture (0.8), realistic face (1.0), moody atmosphere (1.1)"
    )

# --- Write multiple prompts ---

output_file = "easydiffusion_quatermass_prompts.txt"
num_prompts = 20

with open(output_file, "w") as file:
    for _ in range(num_prompts):
        character = random.choice(characters)
        description = random.choice(descriptions)
        location = random.choice(locations)
        prompt = generate_prompt(character, description, location)
        file.write(prompt + "\n\n")

print(f"{num_prompts} EasyDiffusion prompts written to {output_file}")
