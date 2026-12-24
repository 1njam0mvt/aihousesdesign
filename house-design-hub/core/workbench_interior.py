"""Workbench content — Section 1: Interior design (child A).

Pure data only: dicts, tuples and strings. No imports of site modules,
no side effects on import. Parent merges WORKBENCH / PAGE_ADDITIONS /
ALIASES_ADD / COMPARISON_ADD / MENU_FIXES / IMAGES_NEEDED into
core/site_sections.py and renders them through templates/site_section.html.

Honesty rules applied throughout (see BUILD-PLAN.md):
- The site's only true same-room before/after pair is the interior-design
  pair (static/img/features/interior-design-before/after-1200.webp):
  the same empty oak-floor living room, furnished Japandi with a sage sofa.
  Every other page that shows a slider either reuses that pair, clearly
  labelled as the site's example room, or uses the same-photo finish-preview
  tint (cabinet page only).
- No true before/after pair exists for kitchen, bathroom, bedroom, window,
  flooring, ceiling, wall or decor pages, so those pages use the site's
  example-room pair and say so in the slider note. A finish-preview tint
  was NOT used for whole-room redesign pages: a tint only changes colour,
  and would mislead on a page whose tool redesigns the whole room.
- The demo-repo copy said an uploaded photo "stays in your browser / is
  never uploaded". That is not true once Generate is wired to the real
  Pollinations photo workflow, so this module says instead that a photo is
  sent to the image service only when the visitor presses Generate, to make
  their concept. Badges and FAQs use that wording throughout.
- No prices, testimonials, reviews or stats are invented anywhere.
- All photo_preset labels were verified against PHOTO_TASKS in
  core/design_directory.py (2026-12-24). No photo_preset is None.
- No new images are needed: every image referenced below already exists
  on disk (verified with ls). IMAGES_NEEDED is empty.
"""

# Shared option sets (the demo-repo interior page's pickers).
STYLES = (
    "Modern", "Traditional", "Minimalist", "Scandinavian",
    "Mid-Century", "Industrial", "Coastal", "Japandi",
)
ROOM_TYPES = (
    "Living Room", "Kitchen", "Bedroom", "Bathroom", "Dining Room",
    "Home Office", "Kids Room", "Hallway", "Balcony", "Pooja Room",
    "Laundry Room", "Guest Room",
)
DESIGN_MODES = (
    "Redesign", "Furniture Placement", "Empty Room", "Festive Decor",
)

# The site's one true same-room pair, reused (and labelled as such) wherever
# a page has no pair of its own.
INTERIOR_BEFORE = "img/features/interior-design-before-1200.webp"
INTERIOR_AFTER = "img/features/interior-design-after-1200.webp"
INTERIOR_PAIR_NOTE = (
    "This is the site's own example room — the same living room from the "
    "same viewpoint, empty before and furnished after. No true before/after "
    "pair exists for this room yet, so the example room shows what the tool "
    "does instead. A true before and after of your own room comes from "
    "running the tool on your photo."
)
INTERIOR_PAIR_LEAD = (
    "Drag the handle to compare. Both photos show the site's example room: "
    "the same living room, same oak floor, same white wall, same window — "
    "empty on one side, furnished on the other."
)

WORKBENCH = {
    "/features/interior-design": {
        "hero_title": "Transform your space with AI interior design",
        "hero_lead": (
            "Upload a photo of your room, choose the room type and the style "
            "you like, and see how the room could look furnished. Start from "
            "an empty room or restyle the one you already have."
        ),
        "hero_image": INTERIOR_AFTER,
        "hero_alt": (
            "The same living room as the slider below, furnished in Japandi "
            "with a sage sofa and oak furniture"
        ),
        "hero_caption": (
            "The site's own example room — empty in the before photo, "
            "furnished here. Same room, same viewpoint."
        ),
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "panel_title": "Design your room",
        "tabs": [("design", "Design"), ("edit", "Edit")],
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        # Design-tab pickers (from the demo-repo interior page). The Edit tab
        # uses the edit-mode and quick-action groups below, plus a
        # "Describe your changes" textarea (parent template field).
        "groups": [
            {"id": "design-mode", "label": "Design mode", "options": list(DESIGN_MODES), "default": "Redesign"},
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "edit-mode", "label": "Edit mode",
             "options": ["Custom Edit", "Paint Colour", "Surface Design", "Remove Objects"],
             "default": "Custom Edit"},
            {"id": "quick-action", "label": "Quick actions",
             "options": ["Replace", "Add", "Modify", "Lighting", "Merge", "Restyle"],
             "default": ""},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": {
            "id": "room-type-modal",
            "title": "Choose a room type",
            "button_label": "Choose a room type",
            "output_label": "Room type",
            "options": list(ROOM_TYPES),
        },
        "example_images": [
            (INTERIOR_BEFORE, "The site's own empty living room", "Empty living room (site's own)"),
            ("img/tools/interior-empty-room-hardwood.jpg", "Empty room with hardwood floor", "Empty hardwood room"),
            ("img/tools/interior-modern-kitchen.jpg", "Modern kitchen", "Kitchen"),
            ("img/tools/interior-modern-bedroom.jpg", "Modern bedroom", "Bedroom"),
            ("img/tools/interior-modern-bathroom.jpg", "Modern bathroom", "Bathroom"),
            ("img/tools/interior-wide-panoramic.jpg", "Wide living room with chairs and bookcase", "Wide living room"),
        ],
        "prompt_template": (
            "Redesign this {room} in {style} style ({mode}). Keep the existing "
            "windows, doors and room dimensions. Furnish it to fit the space."
        ),
        "photo_preset": ("interiors", "Interior style transfer"),
        "slider": {
            "before": INTERIOR_BEFORE,
            "after": INTERIOR_AFTER,
            "before_alt": "Empty living room with oak floor and a white wall, before furnishing",
            "after_alt": "The same living room furnished in Japandi with a sage sofa and oak furniture",
            "title": "Before and after — an empty room, furnished",
            "lead": (
                "Drag the handle to compare. This is the site's own "
                "before-and-after pair: the same living room from the same "
                "viewpoint — same oak floor, same white wall, same window on "
                "the right. Only the furniture was added."
            ),
            "note": (
                "True same-room pair from the site's own files "
                "(interior-design-before-1200.webp to "
                "interior-design-after-1200.webp). A true before-and-after of "
                "your own room comes from running the tool on your photo."
            ),
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What the interior tool does",
            "items": [
                ("Reads your room first",
                 "It looks at the shape of the room, the light and what is already fixed — doors, windows, built-in storage — before suggesting anything."),
                ("Matches a style to you",
                 "Pick a style and the tool keeps the palette, materials and furniture in that direction instead of mixing everything at once."),
                ("Shows a result in seconds",
                 "You get a furnished concept to compare against your photo, so you can decide what to buy or change before spending anything."),
            ],
        },
        "why": {
            "title": "Why design your room here",
            "items": [
                ("Free, no account",
                 "Try a room without signing up or paying. The tool panel above works on the example photos right now."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Every room, not just living rooms",
                 "Kitchen, bedroom, bathroom, office, dining room and more — pick the room type and the layout follows it."),
                ("Keep what you like",
                 "The Edit tab lets you name what to preserve — the sofa, the floor, the wall openings — and change only the rest."),
                ("Compare, don't guess",
                 "The before-and-after slider puts the starting photo next to the concept, so a bad idea is obvious before you commit."),
                ("Part of the whole house",
                 "When the room works, open the same brief in the AI House Designer and see it in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Choose the room type and style",
                 "Pick from 12 room types and 8 styles, then set the design mode — redesign, furniture placement, empty room or festive decor."),
                ("Generate and download",
                 "Press Generate to see the concept for your photo, then take the brief to the designer or download the concept."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Try kitchen cabinets, bathroom vanities and wardrobes in your own room.",
                 "img/tools/interior-modern-kitchen.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Clear the furniture out of a room photo and see the empty space first.",
                 "img/tools/interior-furnished-living-room-sofa-chairs.jpg", "/features/declutter-empty-room"),
                ("AI Virtual Tour",
                 "Turn a room photo into a short walkthrough video with camera motion.",
                 "img/tools/interior-wide-panoramic.jpg", "/features/image-to-video"),
            ],
        },
        "faq": [
            ("Is the AI interior design tool free?",
             "Yes. The tool panel on this page is free to try on the example photos, and there is no login. The live photo redesign on the site is also free."),
            ("Do I need to sign up?",
             "No. There is no account on this site. Your photo is sent to the image service only when you press Generate, to make your concept."),
            ("What makes a good room photo?",
             "Daylight, taken from a corner so two walls are visible, with the whole room in frame. Avoid photos taken at night or with a strong flash, and keep the camera level."),
            ("Will the result match my room exactly?",
             "No — it is a concept, not a measured drawing. Fixtures can move and apparent sizes can change. Check every idea against your real room and its measurements before buying furniture."),
            ("Can I use the result for my whole house?",
             "Yes. Take the room brief into the AI House Designer and the 3D builder, where the same style can be carried through the floor plan and the other rooms."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room and the worked before-and-after pair on this page, and try again later."),
        ],
        "cta": {
            "title": "Ready to redesign your room?",
            "body": "Upload a photo, pick a style, and see the concept — free, no login.",
            "button": "Try Interior Design now",
        },
        "studio_link": None,
    },
    "/features/tools/room-design-concept": {
        "hero_title": "Room design concept — start from an idea, not a photo",
        "hero_lead": (
            "Describe the room you want and get a design concept with "
            "practical circulation, storage and layered lighting — free, "
            "with no login. Then take the concept into the interior designer "
            "with your own room photo."
        ),
        "hero_image": "img/tools/interior-empty-living-room.jpg",
        "hero_alt": "Bright empty modern room with white walls, dark wood floor and a large black-framed window",
        "hero_caption": "A concept starts from an empty room — this one is a free-to-use example photo.",
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "panel_title": "Design your room concept",
        "tabs": None,
        "upload": {
            "label": "Upload a room photo (optional)",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        "groups": [
            {"id": "design-mode", "label": "Design mode", "options": list(DESIGN_MODES), "default": "Redesign"},
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": {
            "id": "room-type-modal",
            "title": "Choose a room type",
            "button_label": "Choose a room type",
            "output_label": "Room type",
            "options": list(ROOM_TYPES),
        },
        "example_images": None,
        "prompt_template": (
            "Create an interior design concept for a {room} in {style} style "
            "({mode}). Practical circulation, storage and layered lighting."
        ),
        "photo_preset": ("interiors", "Room design concept"),
        "slider": {
            "before": INTERIOR_BEFORE,
            "after": INTERIOR_AFTER,
            "before_alt": "The site's example room, empty, with oak floor and a white wall",
            "after_alt": "The site's example room furnished in Japandi with a sage sofa",
            "title": "Before and after — the site's example room",
            "lead": INTERIOR_PAIR_LEAD,
            "note": INTERIOR_PAIR_NOTE,
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What a room concept gives you",
            "items": [
                ("A layout before the shopping",
                 "See where the seating, storage and walkways go, so furniture is bought to fit the room, not the other way round."),
                ("A style direction to follow",
                 "One palette, one set of materials and one style, so the room reads as a whole instead of a collection of buys."),
                ("A brief you can hand over",
                 "The concept, the room type and the style become the brief for the interior designer, the cabinet tool or a professional."),
            ],
        },
        "why": {
            "title": "Why start with a concept",
            "items": [
                ("Free, no account",
                 "Try a concept without signing up or paying. The panel above works on the example photos right now."),
                ("Decide before you spend",
                 "A concept costs nothing; the wrong sofa does not. Compare the idea against your room first."),
                ("Every room type",
                 "Living room, kitchen, bedroom, bathroom, office and more — pick the room and the layout follows it."),
                ("Keeps circulation in mind",
                 "The concept is built around how people move through the room, not only how it photographs."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so the change is easy to judge."),
                ("Part of the whole house",
                 "When the concept works, open the same brief in the AI House Designer and carry the style through the plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Pick the room type and style",
                 "Choose from 12 room types and 8 styles, then set the design mode for the concept you want."),
                ("Add your photo, or use an example",
                 "Upload your own room photo, or start from an example image to see how the panel works."),
                ("Generate and take it further",
                 "Press Generate to see the concept, then open it in the interior designer with your own photo."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Furnish your own room photo in the style from your concept.",
                 "img/tools/interior-furnished-living-room-sofa-chairs.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage that your concept calls for.",
                 "img/tools/interior-modern-kitchen.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then build the concept on a clean slate.",
                 "img/tools/interior-empty-room-hardwood.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the room design concept tool free?",
             "Yes. The panel on this page is free to try, and there is no login."),
            ("Do I need a photo to get a concept?",
             "No. You can start from the room type and style alone. Adding your own photo makes the concept match your room's shape and light."),
            ("What is the difference from AI Interior Design?",
             "This page builds the idea — room type, style and layout direction. AI Interior Design applies that idea to a photo of your own room."),
            ("Will the concept fit my room?",
             "It is a concept, not a measured drawing. Check door swings, walkways and furniture sizes against your real measurements before buying anything."),
            ("Can I change the style later?",
             "Yes. Pick another style in the panel and generate again — the room type and layout direction stay, the palette and furniture change."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        "cta": {
            "title": "Ready to see your room as a concept?",
            "body": "Pick a room type and a style, and see the idea — free, no login.",
            "button": "Try a Room Concept now",
        },
        "studio_link": None,
    },
    "/use/ai-kitchen-design": {
        "hero_title": "AI kitchen design — see your kitchen before you renovate",
        "hero_lead": (
            "Upload a photo of your kitchen and compare layouts, cabinet "
            "fronts and finishes. Check the route between the sink, hob and "
            "fridge before you spend anything on a renovation."
        ),
        "hero_image": "img/tools/interior-modern-kitchen.jpg",
        "hero_alt": "Modern kitchen with beige gloss cabinets and a white worktop",
        "hero_caption": "A modern kitchen example — free-to-use photo. Your own kitchen photo is what the tool works from.",
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "panel_title": "Design your kitchen",
        "tabs": None,
        "upload": {
            "label": "Upload a kitchen photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        "groups": [
            {"id": "design-mode", "label": "Design mode", "options": list(DESIGN_MODES), "default": "Redesign"},
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Redesign this kitchen in {style} style ({mode}). Keep the "
            "existing plumbing, window and door positions. Improve "
            "circulation, storage and task lighting."
        ),
        "photo_preset": ("interiors", "Kitchen design"),
        "slider": {
            "before": INTERIOR_BEFORE,
            "after": INTERIOR_AFTER,
            "before_alt": "The site's example room, empty, with oak floor and a white wall",
            "after_alt": "The site's example room furnished in Japandi with a sage sofa",
            "title": "Before and after — the site's example room",
            "lead": INTERIOR_PAIR_LEAD,
            "note": INTERIOR_PAIR_NOTE,
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What the kitchen tool does",
            "items": [
                ("Compares layouts on your photo",
                 "A straight run, an L-shape or an island — judged against your actual walls, window and door, not a generic plan."),
                ("Tests cabinet fronts and finishes",
                 "Compare colours and materials on the same kitchen before ordering anything from a showroom or carpenter."),
                ("Keeps the working triangle in view",
                 "Sink, hob and fridge stay within easy reach, with clear space to open drawers and the dishwasher."),
            ],
        },
        "why": {
            "title": "Why plan your kitchen here",
            "items": [
                ("Free, no account",
                 "Try kitchen ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure before you order",
                 "The concept is a starting point — always check the real wall length, door swing and appliance sizes before ordering."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Cabinets and room, together",
                 "When the layout works, open the cabinet designer and plan the storage on the same brief."),
                ("Part of the whole house",
                 "Take the kitchen brief into the AI House Designer and see it against the dining area and the floor plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your kitchen photo",
                 "Photograph it from a corner in daylight, with the whole run of cabinets in frame. Or choose an example image to try the panel."),
                ("Choose the style and mode",
                 "Pick one of 8 styles and a design mode, then name what must stay — the sink, the window, the door."),
                ("Generate and check the measurements",
                 "Press Generate to see the concept, then measure the real wall and check every idea against it."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Plan the kitchen cabinets, drawers and finishes in detail.",
                 "img/tools/interior-modern-kitchen.jpg", "/features/tools/cabinet-design"),
                ("AI Interior Design",
                 "Redesign the adjoining dining or living area in the same style.",
                 "img/tools/interior-furnished-living-room-sofa-chairs.jpg", "/features/interior-design"),
                ("AI Room Cleaner",
                 "Empty the kitchen first, then plan the layout on a clean slate.",
                 "img/tools/interior-empty-room-hardwood.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the AI kitchen design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the kitchen fit my wall?",
             "The concept does not measure your wall. Measure the length, height, door swings and the position of the sink, hob and sockets, and check the concept against those numbers before ordering."),
            ("Can I keep my existing plumbing?",
             "Say so in the panel: name the sink, hob and window as fixed, and the concept keeps them where they are. Moving plumbing is a separate job with its own cost."),
            ("What photo works best?",
             "A corner photo in daylight, with the whole cabinet run and the floor visible. Avoid wide-angle distortion and photos taken at an angle."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        "cta": {
            "title": "Ready to see your kitchen redesigned?",
            "body": "Upload a photo, pick a style, and compare the layout — free, no login.",
            "button": "Try Kitchen Design now",
        },
        "studio_link": None,
    },
    "/use/ai-bathroom-design": {
        "hero_title": "AI bathroom design — plan the shower, basin and storage first",
        "hero_lead": (
            "Upload a photo of your bathroom and compare layouts, vanities "
            "and finishes. Sketch the shower, basin and door swing together "
            "before you commit to tile or fittings."
        ),
        "hero_image": "img/tools/interior-modern-bathroom.jpg",
        "hero_alt": "Modern bathroom with a freestanding tub and a vanity",
        "hero_caption": "A modern bathroom example — free-to-use photo. Your own bathroom photo is what the tool works from.",
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "panel_title": "Design your bathroom",
        "tabs": None,
        "upload": {
            "label": "Upload a bathroom photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        "groups": [
            {"id": "design-mode", "label": "Design mode", "options": list(DESIGN_MODES), "default": "Redesign"},
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Redesign this bathroom in {style} style ({mode}). Keep the "
            "existing plumbing, window and door swing. Improve circulation, "
            "storage and task lighting."
        ),
        "photo_preset": ("interiors", "Bathroom design"),
        "slider": {
            "before": INTERIOR_BEFORE,
            "after": INTERIOR_AFTER,
            "before_alt": "The site's example room, empty, with oak floor and a white wall",
            "after_alt": "The site's example room furnished in Japandi with a sage sofa",
            "title": "Before and after — the site's example room",
            "lead": INTERIOR_PAIR_LEAD,
            "note": INTERIOR_PAIR_NOTE,
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What the bathroom tool does",
            "items": [
                ("Plans around the plumbing",
                 "Shower, basin and WC are placed against the real walls and door swing in your photo, not a generic plan."),
                ("Compares vanities and finishes",
                 "One basin or two, with drawers that actually close — and tile, paint and timber finishes compared on the same room."),
                ("Keeps the small room usable",
                 "Clear floor space, reachable storage and a door that opens fully matter more in a bathroom than in any other room."),
            ],
        },
        "why": {
            "title": "Why plan your bathroom here",
            "items": [
                ("Free, no account",
                 "Try bathroom ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure before you order",
                 "The concept is a starting point — always check the real wall lengths, door swing and pipe positions before ordering."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Vanity and room, together",
                 "When the layout works, open the cabinet designer and plan the vanity storage on the same brief."),
                ("Part of the whole house",
                 "Take the bathroom brief into the AI House Designer and see it against the bedroom and the floor plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your bathroom photo",
                 "Photograph it from the door in daylight, with the shower, basin and floor in frame. Or choose an example image to try the panel."),
                ("Choose the style and mode",
                 "Pick one of 8 styles and a design mode, then name what must stay — the WC, the window, the door swing."),
                ("Generate and check the measurements",
                 "Press Generate to see the concept, then measure the real room and check every idea against it."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Plan the bathroom vanity, drawers and finishes in detail.",
                 "img/tools/interior-modern-bathroom.jpg", "/features/tools/cabinet-design"),
                ("AI Interior Design",
                 "Redesign the adjoining bedroom in the same style.",
                 "img/tools/interior-modern-bedroom.jpg", "/features/interior-design"),
                ("AI Room Cleaner",
                 "Empty the bathroom first, then plan the layout on a clean slate.",
                 "img/tools/interior-empty-room-hardwood.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the AI bathroom design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the fittings fit my bathroom?",
             "The concept does not measure your room. Measure the wall lengths, door swing and pipe positions, and check the concept against those numbers before ordering."),
            ("Can I keep my existing plumbing?",
             "Say so in the panel: name the WC, basin and shower positions as fixed. Moving waste pipes is a separate job with its own cost."),
            ("What photo works best?",
             "A photo from the doorway in daylight, with the floor visible and the door swing clear. Avoid steam, mirrors catching the flash, and wide-angle distortion."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        "cta": {
            "title": "Ready to see your bathroom redesigned?",
            "body": "Upload a photo, pick a style, and compare the layout — free, no login.",
            "button": "Try Bathroom Design now",
        },
        "studio_link": None,
    },
    "/use/ai-bedroom-design": {
        "hero_title": "AI bedroom design — leave space around the bed",
        "hero_lead": (
            "Upload a photo of your bedroom and compare bed positions, "
            "wardrobes and lighting. Leave space around the bed and test the "
            "wardrobe against the door swing before you buy anything."
        ),
        "hero_image": "img/tools/interior-modern-bedroom.jpg",
        "hero_alt": "Modern bedroom with a bed, mirror and carpet",
        "hero_caption": "A modern bedroom example — free-to-use photo. Your own bedroom photo is what the tool works from.",
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "panel_title": "Design your bedroom",
        "tabs": None,
        "upload": {
            "label": "Upload a bedroom photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        "groups": [
            {"id": "design-mode", "label": "Design mode", "options": list(DESIGN_MODES), "default": "Redesign"},
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": None,
        "prompt_template": (
            "Redesign this bedroom in {style} style ({mode}). Keep the "
            "existing bed position, wardrobe and door swing. Improve "
            "circulation, storage and task lighting."
        ),
        "photo_preset": ("interiors", "Bedroom design"),
        "slider": {
            "before": INTERIOR_BEFORE,
            "after": INTERIOR_AFTER,
            "before_alt": "The site's example room, empty, with oak floor and a white wall",
            "after_alt": "The site's example room furnished in Japandi with a sage sofa",
            "title": "Before and after — the site's example room",
            "lead": INTERIOR_PAIR_LEAD,
            "note": INTERIOR_PAIR_NOTE,
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What the bedroom tool does",
            "items": [
                ("Tests the bed position first",
                 "The bed decides the room. Compare it against the window, the wardrobe and the door before anything else is placed."),
                ("Plans wardrobes that open",
                 "Sliding or hinged, floor-to-ceiling or freestanding — checked against the door swing and the space beside the bed."),
                ("Separates sleep from work",
                 "A reading lamp, a small desk or a dressing corner, placed so the bed stays a place to rest."),
            ],
        },
        "why": {
            "title": "Why plan your bedroom here",
            "items": [
                ("Free, no account",
                 "Try bedroom ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure before you order",
                 "The concept is a starting point — always check the real wall lengths, door swing and bed size before ordering."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Wardrobe and room, together",
                 "When the layout works, open the cabinet designer and plan the wardrobe storage on the same brief."),
                ("Part of the whole house",
                 "Take the bedroom brief into the AI House Designer and see it against the bathroom and the floor plan."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your bedroom photo",
                 "Photograph it from a corner in daylight, with the bed, wardrobe and door in frame. Or choose an example image to try the panel."),
                ("Choose the style and mode",
                 "Pick one of 8 styles and a design mode, then name what must stay — the bed, the wardrobe, the window."),
                ("Generate and check the measurements",
                 "Press Generate to see the concept, then measure the real room and check every idea against it."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Cabinet Design",
                 "Plan the wardrobe, drawers and finishes in detail.",
                 "img/tools/interior-modern-bedroom.jpg", "/features/tools/cabinet-design"),
                ("AI Interior Design",
                 "Redesign the adjoining living area in the same style.",
                 "img/tools/interior-furnished-living-room-sofa-chairs.jpg", "/features/interior-design"),
                ("AI Room Cleaner",
                 "Empty the bedroom first, then plan the layout on a clean slate.",
                 "img/tools/interior-empty-room-hardwood.jpg", "/features/declutter-empty-room"),
            ],
        },
        "faq": [
            ("Is the AI bedroom design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the furniture fit my bedroom?",
             "The concept does not measure your room. Measure the wall lengths, door swing and bed size, and check the concept against those numbers before ordering."),
            ("Can I keep my existing wardrobe?",
             "Say so in the panel: name the wardrobe and bed position as fixed, and the concept works around them."),
            ("What photo works best?",
             "A corner photo in daylight, with the bed, wardrobe and door all visible. Avoid photos taken at night or with a strong flash."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        "cta": {
            "title": "Ready to see your bedroom redesigned?",
            "body": "Upload a photo, pick a style, and compare the layout — free, no login.",
            "button": "Try Bedroom Design now",
        },
        "studio_link": None,
    },
}


def _short_page(**overrides):
    """Build a shorter workbench entry (capabilities 3, why 6, steps 3,
    FAQ 6) around the site's example-room pair. The slider is always the
    interior pair, labelled as the site's example room — no true pair
    exists for these rooms. Per-page values arrive in overrides."""
    entry = {
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "tabs": None,
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
        ],
        "modal": None,
        "example_images": None,
        "slider": {
            "before": INTERIOR_BEFORE,
            "after": INTERIOR_AFTER,
            "before_alt": "The site's example room, empty, with oak floor and a white wall",
            "after_alt": "The site's example room furnished in Japandi with a sage sofa",
            "title": "Before and after — the site's example room",
            "lead": INTERIOR_PAIR_LEAD,
            "note": INTERIOR_PAIR_NOTE,
            "wood_tint": False,
        },
        "media": None,
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Redesign the whole room in the same style.",
                 "img/tools/interior-furnished-living-room-sofa-chairs.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan the cabinets and storage for this room.",
                 "img/tools/interior-modern-kitchen.jpg", "/features/tools/cabinet-design"),
                ("AI Room Cleaner",
                 "Empty the room first, then plan on a clean slate.",
                 "img/tools/interior-empty-room-hardwood.jpg", "/features/declutter-empty-room"),
            ],
        },
        "studio_link": None,
    }
    entry.update(overrides)
    return entry


WORKBENCH.update({
    "/features/tools/home-decor-ideas": _short_page(
        hero_title="Home decor ideas — a coordinated room, not a shopping list",
        hero_lead=(
            "Get a decor concept with a coordinated palette, lighting and "
            "furnishings for your room. Repeat one material, leave a clear "
            "focal point, and check the idea against your real room before "
            "buying anything."
        ),
        hero_image="img/tools/interior-furnished-living-room-sofa-chairs.jpg",
        hero_alt="Furnished living room with a sofa and chairs",
        hero_caption="A furnished living room example — free-to-use photo. Your own room photo is what the tool works from.",
        panel_title="Find your decor idea",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "decor-focus", "label": "Decor focus",
             "options": ["Whole Room", "Seating Area", "Wall & Art", "Lighting", "Textiles & Rugs", "Plants & Display"],
             "default": "Whole Room"},
        ],
        prompt_template=(
            "Create a home decor concept for this room in {style} style. "
            "Coordinated palette, lighting and furnishings. Keep the existing "
            "openings and room dimensions."
        ),
        photo_preset=("interiors", "Home decor ideas"),
        capabilities={
            "title": "What decor ideas give you",
            "items": [
                ("One palette for the whole room",
                 "Wall, textiles, lighting and furniture in one direction, so the room reads as a whole instead of a collection of buys."),
                ("A focal point, not clutter",
                 "One thing to look at first — the sofa wall, the window, the art — and everything else supporting it."),
                ("Ideas sized to your room",
                 "The concept is built from your photo, so a rug, lamp or shelf is judged against your actual wall and floor."),
            ],
        },
        why={
            "title": "Why find decor ideas here",
            "items": [
                ("Free, no account",
                 "Try decor ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Decide before you spend",
                 "A concept costs nothing; the wrong rug does not. Compare the idea against your room first."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Every room, one panel",
                 "Living room, bedroom, office and more — the same panel works for each one."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Part of the whole house",
                 "When the decor works, open the same brief in the AI House Designer and carry the palette through the plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph it in daylight, with the wall or corner you want to decorate in frame. Or choose an example image to try the panel."),
                ("Choose the style and focus",
                 "Pick one of 8 styles and what to focus on — the whole room, the seating, the wall, the lighting."),
                ("Generate and check it in the room",
                 "Press Generate to see the concept, then compare the colours and sizes against the real room before buying."),
            ],
        },
        faq=[
            ("Are home decor ideas free here?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Do I need a photo?",
             "No — you can start from a style and focus alone. Adding your own photo makes the concept match your room's shape and light."),
            ("Will the decor fit my room?",
             "It is a concept, not a measured drawing. Check furniture sizes, rug dimensions and clearances against your real measurements before buying."),
            ("Can I try the same idea in another room?",
             "Yes. Use the same style in the panel with a photo of the other room, and the palette carries across while the layout follows the new room."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        cta={
            "title": "Ready to find your decor idea?",
            "body": "Upload a photo, pick a style, and see the concept — free, no login.",
            "button": "Try Home Decor Ideas now",
        },
    ),
    "/features/tools/window-design": _short_page(
        hero_title="Window design — light, frames and treatments that fit the opening",
        hero_lead=(
            "Compare window frames and treatments on a photo of your own "
            "room. Keep the existing openings, match the trim to the room, "
            "and check the light at different times of day."
        ),
        hero_image="img/tools/interior-empty-living-room.jpg",
        hero_alt="Bright empty room with a large black-framed window over water",
        hero_caption="An empty room with a large window — free-to-use photo. Your own room photo is what the tool works from.",
        panel_title="Design your windows",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "window-treatment", "label": "Window treatment",
             "options": ["Sheer Curtains", "Timber Shutters", "Roller Blinds", "Linen Drapes", "No Treatment"],
             "default": "Sheer Curtains"},
        ],
        prompt_template=(
            "Update the window frames and treatments in this room in {style} "
            "style. Preserve the existing openings. Keep the daylight and the "
            "view."
        ),
        photo_preset=("interiors", "Window design"),
        capabilities={
            "title": "What the window tool does",
            "items": [
                ("Keeps the opening, changes the frame",
                 "The window stays where it is. The frame, trim and treatment are what change — so the light and view survive."),
                ("Matches the treatment to the room",
                 "Sheers for soft light, shutters for control, drapes for warmth — judged against your actual window and wall."),
                ("Checks the light, not just the look",
                 "A treatment that blocks the afternoon sun is a different choice from one that frames a view. The concept shows both."),
            ],
        },
        why={
            "title": "Why plan windows here",
            "items": [
                ("Free, no account",
                 "Try window ideas without signing up or paying. The panel above works on the example photos right now."),
                ("The opening stays put",
                 "Windows are structural. The tool works inside the opening you have, instead of inventing a new one."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Light first, fabric second",
                 "The concept keeps the daylight in the picture, so a treatment is judged by the light it leaves, not only by its colour."),
                ("Part of the whole house",
                 "When the windows work, open the same brief in the AI House Designer and see them on the elevation and floor plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the window wall in daylight, straight on, with the floor visible at the bottom. Or choose an example image to try the panel."),
                ("Choose the style and treatment",
                 "Pick one of 8 styles and a window treatment, then name the frame and trim you want to keep."),
                ("Generate and check the light",
                 "Press Generate to see the concept, then look at the real window in morning and evening light before deciding."),
            ],
        },
        faq=[
            ("Is the window design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Can it move or enlarge my window?",
             "No — the tool works inside the opening you have. Moving or enlarging a window is structural work that needs a professional and local approval."),
            ("What photo works best?",
             "A straight-on photo of the window wall in daylight, with the floor visible at the bottom. Avoid wide-angle distortion and photos taken at an angle."),
            ("Will the treatment block my light?",
             "The concept shows the treatment in place, but check the real fabric against your window: hold a sample up at the times of day you use the room."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        cta={
            "title": "Ready to rethink your windows?",
            "body": "Upload a photo, pick a treatment, and see the light — free, no login.",
            "button": "Try Window Design now",
        },
    ),
    "/features/tools/flooring-design": _short_page(
        hero_title="Flooring design — see the floor before you lay it",
        hero_lead=(
            "Compare floor finishes on a photo of your own room. Oak planks, "
            "tile, stone or concrete — judged against your actual light, "
            "walls and furniture, not a showroom sample alone."
        ),
        hero_image="img/tools/interior-empty-room-hardwood.jpg",
        hero_alt="Bright empty room with polished hardwood floors, light tan walls and a large window",
        hero_caption="An empty room with a hardwood floor — free-to-use photo. Your own room photo is what the tool works from.",
        panel_title="Design your floor",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "floor-finish", "label": "Floor finish",
             "options": ["Oak Planks", "Herringbone Wood", "Polished Concrete", "Terracotta Tile", "Marble", "Laminate"],
             "default": "Oak Planks"},
        ],
        prompt_template=(
            "Replace the floor finish in this room in {style} style. "
            "Follow the perspective of the room. Preserve the walls, "
            "openings and daylight."
        ),
        photo_preset=("interiors", "Flooring design"),
        capabilities={
            "title": "What the flooring tool does",
            "items": [
                ("Shows the finish in your room",
                 "The same floor direction, the same light, the same walls — only the finish changes, so the comparison is honest."),
                ("Follows the room's perspective",
                 "Planks and tiles run with the room's lines, so the scale of the finish is judged the way it would look laid."),
                ("Compares finishes side by side",
                 "Oak against concrete, tile against timber — on the same photo, so the difference is the finish, not the room."),
            ],
        },
        why={
            "title": "Why plan flooring here",
            "items": [
                ("Free, no account",
                 "Try floor finishes without signing up or paying. The panel above works on the example photos right now."),
                ("Decide before you order",
                 "Flooring is bought by the square metre and laid for years. Compare the finish in your room first."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Check it against a real sample",
                 "The concept shows the direction; a real sample in your room, in your light, confirms the colour and texture."),
                ("Part of the whole house",
                 "When the floor works, open the same brief in the AI House Designer and carry the finish through the plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the room from a corner in daylight, with as much floor visible as possible. Or choose an example image to try the panel."),
                ("Choose the style and finish",
                 "Pick one of 8 styles and a floor finish, then name what must stay — the walls, the skirting, the door."),
                ("Generate and check a real sample",
                 "Press Generate to see the concept, then compare a real sample of the finish in your room before ordering."),
            ],
        },
        faq=[
            ("Is the flooring design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the floor finish match the photo exactly?",
             "No — it is a concept. Colours on screen describe a direction and may not match a product sample. Check a real sample in your room, in daylight and evening light."),
            ("How much flooring do I need?",
             "Measure the net room area — for example, a 4 m by 3 m room starts with 12 square metres before cuts and supplier allowance. Ask the supplier for coverage and waste allowance before ordering."),
            ("Can I compare two finishes?",
             "Yes. Generate one finish, then pick another in the panel and generate again on the same photo — the room stays the same, only the finish changes."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        cta={
            "title": "Ready to see a new floor in your room?",
            "body": "Upload a photo, pick a finish, and compare it — free, no login.",
            "button": "Try Flooring Design now",
        },
    ),
    "/features/tools/ceiling-design": _short_page(
        hero_title="Ceiling design — finish and light the fifth wall",
        hero_lead=(
            "Compare ceiling finishes and layered lighting on a photo of "
            "your own room. Sketch the fixtures around the ceiling you have, "
            "and keep the room's proportions in view."
        ),
        hero_image="img/tools/interior-wide-panoramic.jpg",
        hero_alt="Wide living room with chairs near a lamp and a wooden bookcase",
        hero_caption="A wide living room example — free-to-use photo. Your own room photo is what the tool works from.",
        panel_title="Design your ceiling",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "ceiling-finish", "label": "Ceiling finish",
             "options": ["Flat White", "Timber Beams", "Coffered", "False Ceiling with Cove Light", "Exposed Concrete"],
             "default": "Flat White"},
        ],
        prompt_template=(
            "Propose a ceiling finish and layered lighting for this room in "
            "{style} style. Preserve the room proportions and the existing "
            "openings."
        ),
        photo_preset=("interiors", "Ceiling design"),
        capabilities={
            "title": "What the ceiling tool does",
            "items": [
                ("Shows the ceiling in your room",
                 "The finish and the lights are placed on your actual ceiling height and shape, not a generic render."),
                ("Layers the lighting",
                 "Task light where you read or work, ambient light for the room, accent light for a wall or shelf — planned together."),
                ("Keeps the proportions honest",
                 "A low ceiling and a double-height room take different treatments. The concept works with the height you have."),
            ],
        },
        why={
            "title": "Why plan ceilings here",
            "items": [
                ("Free, no account",
                 "Try ceiling ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Light before fittings",
                 "Choose the lighting for tasks before accents, then sketch the ceiling around the fixtures — not the other way round."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Mind the services above",
                 "Wiring, fans and air-conditioning decide what a ceiling can carry. The tool shows the look; your electrician confirms the layout."),
                ("Part of the whole house",
                 "When the ceiling works, open the same brief in the AI House Designer and see it against the floor plan and section."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the room from a corner in daylight, with the ceiling and the main light visible. Or choose an example image to try the panel."),
                ("Choose the style and finish",
                 "Pick one of 8 styles and a ceiling finish, then name what must stay — the fan, the height, the beams."),
                ("Generate and check the services",
                 "Press Generate to see the concept, then check wiring, fan and air-conditioning positions before deciding."),
            ],
        },
        faq=[
            ("Is the ceiling design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Can it lower my ceiling?",
             "The concept can show a false ceiling, but the real work changes headroom, wiring and ventilation. Check the finished height and services with a professional before committing."),
            ("What photo works best?",
             "A corner photo in daylight, with the ceiling, the main light fitting and the walls all visible. Keep the camera level."),
            ("How do I choose the lighting?",
             "Start with the tasks: reading, cooking, working. Place task light for those first, then ambient and accent light around them."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        cta={
            "title": "Ready to finish your ceiling?",
            "body": "Upload a photo, pick a finish, and see the lighting — free, no login.",
            "button": "Try Ceiling Design now",
        },
    ),
    "/features/tools/wall-design": _short_page(
        hero_title="Wall design — panelling, paint and texture that fit the wall",
        hero_lead=(
            "Explore wall panelling and paint finishes on a photo of your own "
            "room. Keep the openings and the perspective, and compare the "
            "finish in your light before buying a full batch."
        ),
        hero_image="img/tools/interior-furnished-living-room.jpg",
        hero_alt="Furnished loft living room with an emerald sofa against a brick wall",
        hero_caption="A loft living room with a brick wall — free-to-use photo. Your own room photo is what the tool works from.",
        panel_title="Design your walls",
        upload={
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        groups=[
            {"id": "design-style", "label": "Design style", "options": list(STYLES), "default": "Modern"},
            {"id": "wall-finish", "label": "Wall finish",
             "options": ["Paint", "Wall Panelling", "Exposed Brick", "Wallpaper", "Lime Plaster", "Timber Cladding"],
             "default": "Paint"},
        ],
        prompt_template=(
            "Explore wall panelling and paint finishes for this room in "
            "{style} style. Preserve the openings and the original "
            "perspective."
        ),
        photo_preset=("interiors", "Wall design"),
        capabilities={
            "title": "What the wall tool does",
            "items": [
                ("Shows the finish on your wall",
                 "Panelling, paint or brick is placed on your actual wall, with your window and door in place — not a showroom swatch."),
                ("Keeps the openings where they are",
                 "The door, window and fixed joinery stay put. Only the surface between them changes."),
                ("Compares finishes in your light",
                 "The same wall in daylight and under your lamps can look like two different colours. The concept keeps your light in view."),
            ],
        },
        why={
            "title": "Why plan walls here",
            "items": [
                ("Free, no account",
                 "Try wall finishes without signing up or paying. The panel above works on the example photos right now."),
                ("Start with the strong material",
                 "If the room already has patterned tile or exposed brick, start the palette with that material and build around it."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The example before-and-after pair shows the same room empty and furnished, so a change is easy to judge."),
                ("Check swatches in the room",
                 "The concept shows the direction; place real samples beside one another on the wall, in daylight and evening light."),
                ("Part of the whole house",
                 "When the wall works, open the same brief in the AI House Designer and carry the finish through the plan."),
            ],
        },
        steps={
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Photograph the wall in daylight, straight on, with the floor visible at the bottom. Or choose an example image to try the panel."),
                ("Choose the style and finish",
                 "Pick one of 8 styles and a wall finish, then name what must stay — the door, the window, the skirting."),
                ("Generate and check real samples",
                 "Press Generate to see the concept, then compare real samples on the wall before buying a full batch."),
            ],
        },
        faq=[
            ("Is the wall design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Will the paint colour match the photo?",
             "No — it is a concept. Colours on screen describe a direction and may not match a product swatch. Compare paint at the window and in the far corner, in daylight and evening light, before buying."),
            ("Can it change a wall with a door or window?",
             "Yes — the finish is applied around the opening, and the opening itself stays where it is. Moving a door or window is structural work."),
            ("What photo works best?",
             "A straight-on photo of the wall in daylight, with the floor visible at the bottom. Avoid wide-angle distortion and photos taken at an angle."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room on this page, and try again later."),
        ],
        cta={
            "title": "Ready to rethink your walls?",
            "body": "Upload a photo, pick a finish, and see the wall — free, no login.",
            "button": "Try Wall Design now",
        },
    ),
})

WORKBENCH.update({
    "/features/declutter-empty-room": {
        "hero_title": "AI room cleaner: clear your room of all furniture",
        "hero_lead": (
            "Remove the sofa, the rug, the clutter — and see the room itself. "
            "An empty room is the honest starting point for any redesign."
        ),
        "hero_image": INTERIOR_BEFORE,
        "hero_alt": "The site's own empty living room with oak floor and a white wall",
        "hero_caption": "The goal: a clean, empty room with the floor and walls intact — this is the site's own empty room.",
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "panel_title": "Clean your room",
        "tabs": None,
        "upload": {
            "label": "Upload a room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        "groups": [
            {"id": "room-type", "label": "Room type",
             "options": ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Office", "Dining Room"],
             "default": "Living Room"},
        ],
        "selects": [
            {"id": "model", "label": "Model", "options": ["Basic", "Advanced"]},
            {"id": "count", "label": "Number of images", "options": ["1", "2", "3", "4"]},
        ],
        "modal": None,
        "example_images": [
            (INTERIOR_AFTER, "The site's own furnished living room", "Furnished living room (site's own)"),
            ("img/tools/interior-furnished-living-room.jpg", "Furnished loft living room", "Furnished loft"),
            ("img/tools/interior-modern-bedroom.jpg", "Modern bedroom", "Bedroom"),
            ("img/tools/interior-modern-kitchen.jpg", "Modern kitchen", "Kitchen"),
        ],
        "prompt_template": (
            "Remove the freestanding furniture and restore the floor and "
            "walls behind it in this {room}. Keep the installed fixtures, "
            "doors and windows."
        ),
        "photo_preset": ("interiors", "Furniture removal"),
        "slider": {
            # The interior pair REVERSED: furnished -> empty. Same room,
            # same viewpoint — a true pair, used the other way round.
            "before": INTERIOR_AFTER,
            "after": INTERIOR_BEFORE,
            "before_alt": "Furnished living room with sage sofa before cleaning",
            "after_alt": "The same living room empty, oak floor and white wall kept",
            "title": "Before and after — furnished, then empty",
            "lead": (
                "Drag the handle to compare. This is the site's own "
                "before-and-after pair used in reverse: the furnished room "
                "and the empty room are the same living room from the same "
                "viewpoint — same oak floor, same white wall, same window. "
                "Dragging shows the furniture leaving and the room itself "
                "staying put."
            ),
            "note": (
                "True same-room pair from the site's own files "
                "(interior-design-after-1200.webp to "
                "interior-design-before-1200.webp), reversed for cleaning. "
                "No true same-room pair exists in the repo for any other "
                "room, so the other example photos on this page are labelled "
                "as separate examples."
            ),
            "wood_tint": False,
        },
        "media": None,
        "capabilities": {
            "title": "What the room cleaner does",
            "items": [
                ("Removes furniture in one go",
                 "Sofas, chairs, rugs and loose clutter are taken out of the photo, so you can judge the room instead of the things in it."),
                ("Keeps the room itself",
                 "Walls, floor, doors and windows stay where they are. The empty room should still be recognisably your room."),
                ("Works for any room",
                 "Living room, bedroom, kitchen, bathroom, office or dining room — the same panel clears each one."),
            ],
        },
        "why": {
            "title": "Why empty the room first",
            "items": [
                ("Free, no account",
                 "Try it on the example photos right now, without signing up or paying."),
                ("See the real space",
                 "Furniture hides the size of a room. Empty, you can see the light, the proportions and the awkward corners."),
                ("Faster redesigns",
                 "Every other tool on this site works better from an empty photo — interior design, cabinets and virtual tours included."),
                ("Your photo is only used for your design",
                 "Your photo is sent to the image service only when you press Generate, to make your concept."),
                ("Compare, don't guess",
                 "The before-and-after slider puts the furnished room next to the empty one, so you can check what was kept."),
                ("Part of the whole house",
                 "When the room is empty, open the same brief in the AI House Designer and plan the room from scratch."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload your room photo",
                 "Take it from a corner, in daylight, with the whole room in frame. Or choose an example image to try the panel."),
                ("Pick the room type",
                 "Living room, bedroom, kitchen, bathroom, office or dining room — the cleaner keeps the surfaces that belong to that room."),
                ("Generate and download",
                 "Press Generate to see the worked example, then use the empty photo as the starting point for your redesign."),
            ],
        },
        "explore": {
            "title": "Explore more AI tools for every room",
            "cards": [
                ("AI Interior Design",
                 "Furnish the empty room again, in a style you choose.",
                 "img/tools/interior-furnished-living-room.jpg", "/features/interior-design"),
                ("AI Cabinet Design",
                 "Plan cabinets and storage on the clean, empty wall.",
                 "img/tools/interior-modern-kitchen.jpg", "/features/tools/cabinet-design"),
                ("AI Virtual Tour",
                 "Turn the empty room into a short walkthrough video.",
                 "img/tools/interior-wide-panoramic.jpg", "/features/image-to-video"),
            ],
        },
        "faq": [
            ("Is the AI room cleaner free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("What does it remove?",
             "Furniture and loose objects — sofas, chairs, tables, rugs, clutter. Fixed things like doors, windows, radiators and built-in storage stay."),
            ("Will the floor under the sofa look real?",
             "It is rebuilt as a visual guess from the visible floor around it. It usually looks right in a photo, but check it against the real room before relying on the colour or condition."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What do I do with the empty room?",
             "Use it as the starting photo for the interior designer, the cabinet tool or the virtual tour — all three work better from an empty room."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example room and the worked before-and-after pair on this page, and try again later."),
        ],
        "cta": {
            "title": "Ready to see your room empty?",
            "body": "Upload a photo and clear the furniture — free, no login.",
            "button": "Try Room Cleaner now",
        },
        "studio_link": None,
    },
    "/features/tools/cabinet-design": {
        "hero_title": "Visualise custom cabinet designs in your space",
        "hero_lead": (
            "Upload a photo of your kitchen, bathroom or bedroom, choose the "
            "cabinet type, colour and finish, and compare the look before "
            "you order anything."
        ),
        "hero_image": "img/tools/interior-modern-kitchen.jpg",
        "hero_alt": "Modern kitchen with beige gloss cabinets and a white worktop",
        "hero_caption": "The one kitchen used across this page — beige gloss cabinets, white worktop. Every cabinet image below is this same kitchen.",
        "badges": ["Free to try", "No signup", "Your photo is only used for your design"],
        "panel_title": "Design your cabinets",
        "tabs": None,
        "upload": {
            "label": "Upload a cabinet or room photo",
            "hint": "JPG, PNG or WebP. It is sent to the image service only when you press Generate, to make your concept.",
        },
        "groups": [
            {"id": "cabinet-type", "label": "Cabinet type",
             "options": ["Kitchen Cabinets", "Bathroom Vanity", "Wardrobe", "Walk-in Closet", "Built-in Storage", "TV Unit"],
             "default": "Kitchen Cabinets"},
            {"id": "cabinet-style", "label": "Cabinet style", "options": list(STYLES), "default": "Modern"},
            {"id": "door-style", "label": "Door style",
             "options": ["No Preference", "Flat Panel", "Shaker", "Glass Front", "Louvred"],
             "default": "No Preference"},
            {"id": "cabinet-colour", "label": "Cabinet colour",
             "options": ["White", "Black", "Grey", "Beige", "Natural Wood", "Custom"],
             "default": "White"},
        ],
        "selects": [
            {"id": "material", "label": "Material / finish",
             "options": ["Laminate", "Solid wood", "Matte lacquer", "High gloss", "Glass", "Metal frame"]},
            {"id": "ratio", "label": "Image ratio",
             "options": ["16:9", "4:3", "1:1", "3:4", "9:16", "3:2", "Auto"]},
            {"id": "count", "label": "Number of images", "options": ["1", "2", "3", "4"]},
        ],
        "modal": None,
        "example_images": [
            ("img/tools/interior-modern-kitchen.jpg", "Modern kitchen with cabinets", "Kitchen"),
            ("img/tools/interior-modern-bathroom.jpg", "Modern bathroom with vanity", "Bathroom vanity"),
            ("img/tools/cabinet-walk-in-closet.jpg", "Walk-in closet with open shelving", "Walk-in closet"),
            ("img/tools/interior-modern-bedroom.jpg", "Modern bedroom", "Bedroom"),
        ],
        "prompt_template": (
            "Design cabinets for this room in {style} style. Keep the "
            "existing walls, openings and room dimensions. Plan the storage "
            "— drawers, hanging space and shelves — not only the fronts."
        ),
        "photo_preset": ("interiors", "Furniture generator"),
        "slider": {
            # Dec 23 decision: NO true same-room cabinet before/after pair
            # exists in the site's files, so both sides are the SAME kitchen
            # photo and the after side carries a labelled finish-preview
            # tint (wood_tint). The old mismatched pair (an empty room next
            # to a different kitchen) was removed, not reused.
            "before": "img/tools/interior-modern-kitchen.jpg",
            "after": "img/tools/interior-modern-kitchen.jpg",
            "before_alt": "The kitchen as photographed, beige gloss cabinets",
            "after_alt": "The same kitchen with a natural wood finish preview tint",
            "title": "One kitchen, two cabinet finishes",
            "lead": (
                "Drag the handle to compare. Both sides are the SAME kitchen "
                "photo — the kitchen from the hero above. The left side is "
                "the kitchen as photographed; the right side is a finish "
                "preview tint (natural wood) applied to the same photo, so "
                "you can judge the colour change without the room changing "
                "underneath it. This is a preview tint, not a generated "
                "redesign: no true same-room cabinet before/after pair "
                "exists in the site's files. Upload your photo to see your "
                "own cabinets."
            ),
            "note": (
                "Same photo on both sides, so the walls, floor, window and "
                "camera never change — only the finish tint."
            ),
            "wood_tint": True,
        },
        "media": None,
        "capabilities": {
            "title": "What the cabinet tool does",
            "items": [
                ("See cabinets in your own room",
                 "Start from a photo of your kitchen, bathroom or bedroom, so the cabinets are judged against your actual walls, light and floor."),
                ("Try colour and finish first",
                 "Switch between white, wood, grey and gloss finishes and compare them side by side before you pay a carpenter or a showroom."),
                ("Plan the storage, not just the look",
                 "Choose the cabinet type — kitchen, vanity, wardrobe, closet — and think about drawers, hanging space and shelves, not only the fronts."),
            ],
        },
        "why": {
            "title": "Why plan cabinets here",
            "items": [
                ("Free, no account",
                 "Try cabinet ideas without signing up or paying. The panel above works on the example photos right now."),
                ("Measure twice, order once",
                 "The concept is a starting point — always check the real wall length, door swing and appliance sizes before ordering."),
                ("Every room, one panel",
                 "Kitchen, bathroom, bedroom and living room storage all use the same panel, so you can compare finishes across rooms."),
                ("Keep the services in mind",
                 "Sinks, hobs and sockets decide where cabinets can go. The tool shows the look; your plumber and electrician confirm the layout."),
                ("Compare, don't guess",
                 "The finish slider uses one kitchen photo on both sides, so the colour change is obvious and the room never jumps."),
                ("Part of the whole house",
                 "When the cabinets work, open the same brief in the AI House Designer and see them in the floor plan and 3D model."),
            ],
        },
        "steps": {
            "title": "How it works",
            "items": [
                ("Upload a photo",
                 "Photograph the wall where the cabinets will go, in daylight, straight on. Or choose an example image to try the panel."),
                ("Choose type, colour and finish",
                 "Pick the cabinet type, door style, colour and material, then set the image ratio and how many versions to compare."),
                ("Generate and compare",
                 "Press Generate to see the worked example, then take the measurements to your carpenter or showroom."),
            ],
        },
        # Six cabinet idea cards (the demo-repo idea grid). Each card is a
        # separate example room, not the same kitchen — only the kitchen card
        # is the same kitchen as the hero and the finish slider above.
        # Note for parent: this explore section intentionally has 6 cards,
        # not the usual 3 (task requirement for the cabinet flagship).
        "explore": {
            "title": "Cabinet ideas to start from",
            "cards": [
                ("Modern kitchen cabinets",
                 "Flat fronts, slim handles and a light worktop.",
                 "img/tools/interior-modern-kitchen.jpg", "/use/ai-kitchen-design"),
                ("Bathroom vanity cabinet ideas",
                 "One basin or two, with drawers that actually close.",
                 "img/tools/interior-modern-bathroom.jpg", "/use/ai-bathroom-design"),
                ("Walk-in closet storage ideas",
                 "Open shelves, hanging rails and drawers in one run.",
                 "img/tools/cabinet-walk-in-closet.jpg", "/use/ai-closet-design"),
                ("Built-in wardrobe ideas",
                 "Floor-to-ceiling storage that fits the wall, not the other way round.",
                 "img/tools/interior-modern-bedroom.jpg", "/use/ai-bedroom-design"),
                ("Built-in storage solutions",
                 "TV units and sideboards that hide the clutter.",
                 "img/tools/interior-furnished-living-room-sofa-chairs.jpg", "/features/tools/furniture-generator"),
                ("Custom storage ideas",
                 "Bookshelves, display niches and window seats built to measure.",
                 "img/tools/interior-wide-panoramic.jpg", "/features/interior-design"),
            ],
        },
        "faq": [
            ("Is the AI cabinet design tool free?",
             "Yes. The panel on this page is free to try on the example photos, and there is no login."),
            ("Can I use it for a kitchen and a bathroom?",
             "Yes — pick the cabinet type in the panel. Kitchen cabinets, bathroom vanities, wardrobes, walk-in closets, built-in storage and TV units all use the same workflow."),
            ("Will the cabinets fit my wall?",
             "The concept does not measure your wall. Measure the length, height, door swings and the position of sinks, hobs and sockets, and check the concept against those numbers before ordering."),
            ("What photo works best?",
             "A straight-on photo of the wall in daylight, with the floor visible at the bottom. Avoid wide-angle distortion and photos taken at an angle."),
            ("Do I need to sign up?",
             "No. There is no account on this site, and your photo is sent to the image service only when you press Generate."),
            ("What happens if image generation is unavailable?",
             "The panel says so plainly and stays usable: you can still explore the illustrated example kitchen and the finish slider on this page, and try again later."),
        ],
        "cta": {
            "title": "Ready to see new cabinets in your room?",
            "body": "Upload a photo, pick a colour and finish, and compare the look — free, no login.",
            "button": "Try Cabinet Design now",
        },
        "studio_link": None,
    },
})


# ---------------------------------------------------------------------------
# Page additions (parent merges into PAGES in core/site_sections.py).
# Only two pages need additions:
# - /features/interior-design: the existing PAGES entry already has the
#   right title/summary, but its long guide sections are replaced by the
#   workbench at render time, so a concise replacement is kept here for
#   any non-workbench rendering. Title/summary/action/image/alt/related
#   are deliberately omitted so the existing values are kept.
# - /features/tools/cabinet-design: a NEW page (currently a 404), so the
#   full Page fields are given.
# Every other workbench page keeps its existing PAGES entry as-is.
# ---------------------------------------------------------------------------
PAGE_ADDITIONS = {
    "/features/interior-design": {
        "sections": (
            ("Measure before you redesign",
             "Write down the usable width and depth, ceiling height, each door opening, and the locations of radiators, outlets and fixed joinery. Measure to the inside faces of the walls and check for projecting trim. Record the position of a window from the nearest corner so the same measurements can be used to place furniture in Plan Studio."),
            ("A worked living room brief",
             "Consider a 4.2 m by 3.4 m living room. Compare a 2.1 m sofa and a 1.8 m sofa against the same wall: the shorter sofa leaves 30 cm more wall length for a side table or circulation. Make a second plan with the chair pulled out and the entry door open — if people cannot get from the door to the adjoining space easily, move the table or choose shallower furniture before changing the room's palette."),
            ("Copy-ready prompts",
             "For a living room, try: Keep the existing window and doorway. Add a low oak coffee table, sage sofa and linen curtain. For a bedroom, try: Keep the wardrobe and bed position. Compare a warm wall finish and lamps with enough clearance beside the bed. If the result changes the room shell, re-state the fixed features and compare the result against the original viewpoint."),
        ),
    },
    "/features/tools/cabinet-design": {
        "title": "AI Cabinet Design",
        "summary": (
            "See new cabinets in your own room before you buy. Try kitchen "
            "cabinets, bathroom vanities, wardrobes and walk-in closets — "
            "free, no login."
        ),
        "sections": (
            ("Measure the wall first",
             "Record the wall length and height, door swings, and the positions of sinks, hobs and sockets before choosing a cabinet type. A concept cannot measure your wall — check every idea against those numbers before ordering."),
            ("Choose the storage, not just the fronts",
             "Decide what goes inside before the door style: drawers for pots, hanging rails for clothes, shelves for display. The fronts are the last choice, not the first."),
            ("Compare finishes on the same photo",
             "White, wood, grey and gloss look different in your light than in a showroom. Compare them on the same photo of your room, then check a real sample against the wall."),
        ),
        "action": (
            "Open the photo studio",
            "/design-studio/?group=interiors&preset=Furniture+generator#photo-studio",
        ),
        "image": "tools/interior-modern-kitchen.jpg",
        "alt": "Modern kitchen with beige gloss cabinets and a white worktop",
        "related": ("/features/interior-design", "/features/declutter-empty-room", "/use/ai-kitchen-design"),
        "kind": "feature",
    },
}


# /features/tools/furniture-removal is a pure duplicate of the Declutter &
# Empty Room page (same PHOTO_TASKS preset, "Furniture removal"): 301 it to
# the canonical page rather than building a second page.
ALIASES_ADD = {
    "/features/tools/furniture-removal": "/features/declutter-empty-room",
}


# No new before/after pairs: the only true pair in this section is the
# interior-design pair, which is already in COMPARISON_IMAGES in
# site_sections.py. Nothing else in this section has a true pair.
COMPARISON_ADD = {}


# No LEGACY_FEATURE_LABELS corrections needed: "Furniture removal" already
# maps to /features/declutter-empty-room and "AI room design" already maps
# to /features/tools/room-design-concept.
MENU_FIXES = []


# No new images needed: every image referenced above already exists on disk
# (static/img/features/interior-design-before/after-1200.webp and the ten
# Pexels files under static/img/tools/, sources in the demo-repo README.md).
IMAGES_NEEDED = []
