# -*- coding: utf-8 -*-
html_path = r'd:\Raghav\coding\landonorris\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Let's inspect the exact closing of horizontal track
idx = content.find('class="horizontal-track"')
end_s3 = content.find('</section>', idx)
closing_snippet = content[end_s3-100:end_s3+11]
print("Current closing snippet:")
print(repr(closing_snippet))

# We need:
# </div> (closes horizontal-track)
# </div> (closes horizontal-pin-sticky)
# </div> (closes horizontal-pin-spacer)
# </div> (closes horizontal-pin-wrap)
# </div> (closes c is-horiz-scroll)
# <div data-nav-theme-target="dark" class="sticky-track-theme-change"></div>
# </section>

correct_closing = '</div></div></div></div></div><div data-nav-theme-target="dark" class="sticky-track-theme-change"></div></section>'

# Let's check how many divs are there right now:
import re
m = re.search(r'(</div>\s*)+<div data-nav-theme-target="dark"', content)
if m:
    print("Found match:", repr(m.group(0)))
    content = content[:m.start()] + '</div></div></div></div></div>' + content[m.end()-len('<div data-nav-theme-target="dark"'):]
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully corrected horizontal track closing divs!")
