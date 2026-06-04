# playwright-cli - Browser Automation Skill

## Description
Use playwright-cli for browser automation tasks: opening pages, taking screenshots, filling forms, clicking elements, and extracting content. This skill provides guidance for using playwright-cli's 83 commands effectively.

## When to Use
- Opening and navigating web pages
- Taking screenshots or capturing page content
- Filling forms and clicking buttons
- Extracting page data (titles, HTML, text)
- Testing web applications
- Automating browser workflows
- Scraping web content (ethical use only)

## Core Commands Reference

### Browser Control
```bash
# Open browser and navigate
playwright-cli open <url>

# Close browser
playwright-cli close

# New tab
playwright-cli tab:new

# Switch tabs
playwright-cli tab:switch <index>
```

### Navigation
```bash
# Go to URL
playwright-cli goto <url>

# Go back/forward
playwright-cli go:back
playwright-cli go:forward

# Reload page
playwright-cli reload
```

### Screenshots & Content
```bash
# Take screenshot
playwright-cli screenshot --filename <name.png>

# Get page title
playwright-cli title

# Get page content (HTML)
playwright-cli content

# Get page text
playwright-cli text

# Execute JavaScript
playwright-cli eval "<javascript-expression>"
```

### Interactions
```bash
# Click element
playwright-cli click <selector>

# Type text
playwright-cli type <selector> "<text>"

# Press key
playwright-cli press <key>

# Wait for element
playwright-cli wait <selector>

# Select dropdown option
playwright-cli select <selector> "<value>"
```

### Mouse & Keyboard
```bash
# Mouse movements
playwright-cli mouse:move <x> <y>
playwright-cli mouse:click
playwright-cli mouse:doubleclick

# Keyboard input
playwright-cli keyboard:type "<text>"
playwright-cli keyboard:press <key>
```

### Network & Storage
```bash
# Intercept requests
playwright-cli route:block <pattern>
playwright-cli route:mock <pattern> <response>

# Storage operations
playwright-cli storage:get <key>
playwright-cli storage:set <key> <value>
playwright-cli cookies:get
playwright-cli cookies:set <name> <value>
```

## Usage Patterns

### Pattern 1: Quick Screenshot
```bash
playwright-cli open https://example.com
playwright-cli screenshot --filename screenshot.png
playwright-cli close
```

### Pattern 2: Form Filling
```bash
playwright-cli open https://example.com/login
playwright-cli type "#username" "myuser"
playwright-cli type "#password" "mypass"
playwright-cli click "button[type=submit]"
playwright-cli wait ".dashboard"
playwright-cli screenshot --filename after-login.png
playwright-cli close
```

### Pattern 3: Content Extraction
```bash
playwright-cli open https://example.com
playwright-cli eval "document.querySelector('h1').textContent"
playwright-cli eval "Array.from(document.querySelectorAll('.item')).map(e => e.textContent)"
playwright-cli close
```

### Pattern 4: Multi-page Workflow
```bash
playwright-cli open https://example.com
playwright-cli tab:new
playwright-cli goto https://example.com/page2
playwright-cli tab:switch 0
playwright-cli screenshot --filename page1.png
playwright-cli tab:switch 1
playwright-cli screenshot --filename page2.png
playwright-cli close
```

## Important Notes

1. **Selectors**: Use CSS selectors or XPath
   - CSS: `#id`, `.class`, `tag`, `[attribute="value"]`
   - XPath: `xpath=//div[@class="example"]`

2. **Wait Strategies**: Always wait for elements before interacting
   ```bash
   playwright-cli wait ".element"
   playwright-cli click ".element"
   ```

3. **Screenshots**: Saved to current working directory
   - Default: `C:\Users\yangc\.openclaw-autoclaw\workspace`
   - Use absolute paths if needed

4. **JavaScript Evaluation**: Use `eval` for custom extraction
   ```bash
   # Get element text
   playwright-cli eval "document.querySelector('h1').innerText"
   
   # Get multiple elements
   playwright-cli eval "Array.from(document.querySelectorAll('.item')).map(e => e.textContent).join(', ')"
   ```

5. **Error Handling**: If a command fails, check:
   - Selector syntax
   - Page load timing (add wait)
   - Element visibility

## Common Issues

### Element not found
- Add `wait` before interaction
- Check selector syntax
- Verify element is visible

### Page not loaded
- Add delay after `open` or `goto`
- Use `wait` for specific elements

### Screenshot empty
- Wait for page content to load
- Check viewport size

## Advanced Features

### DevTools Access
```bash
playwright-cli devtools:open
playwright-cli devtools:close
```

### Console Logs
- Automatically saved to `.playwright-cli\console-*.log`

### Page Snapshots
- Automatically saved to `.playwright-cli\page-*.yml`

### Browser Sessions
```bash
# List sessions
playwright-cli session:list

# Attach to session
playwright-cli session:attach <id>

# Detach from session
playwright-cli session:detach
```

## Ethical Use

⚠️ **Important**: Only use for:
- Your own websites/applications
- Websites that allow automation (check robots.txt)
- Testing and development purposes
- Data extraction with permission

Do NOT use for:
- Unauthorized scraping
- Circumventing access controls
- Spamming or malicious activities
