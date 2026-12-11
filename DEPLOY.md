# Publishing the manual at www.tgdrives.cz/docs/

```
https://www.tgdrives.cz/docs/                          language choice (sends visitors to cs or en)
https://www.tgdrives.cz/docs/cs/TGZ/TGZ-D-48-13_26/param/
https://www.tgdrives.cz/docs/en/TGZ/TGZ-D-48-13_26/param/
https://www.tgdrives.cz/docs/sitemap.xml               sitemap index (cs + en, with hreflang)
```

`python tools/site.py build` creates `site/`. That folder **is** `/docs/` on the web server:
plain static files (HTML, images, search index). No PHP, no Node and no database are needed.
GitHub Actions (`.github/workflows/deploy.yml`) builds it on every push to `main` and copies it to the server with rsync over SSH.

## 1. Server (one time)

1. **Folder and user.** Create a folder and a deploy user that may write to it. For example, the files go to `/var/www/tgdrives-docs/docs/`:

   ```sh
   sudo adduser --disabled-password docs-deploy
   sudo mkdir -p /var/www/tgdrives-docs/docs
   sudo chown -R docs-deploy: /var/www/tgdrives-docs
   ```

2. **SSH key for GitHub Actions.** Generate the key on any machine, not on the server:

   ```sh
   ssh-keygen -t ed25519 -N "" -f docs_deploy_key -C github-actions-docs
   ```

   Append `docs_deploy_key.pub` to `/home/docs-deploy/.ssh/authorized_keys` on the server. The server needs `rsync` installed.

3. **Web server.** Serve `/docs/` from that folder *before* the request reaches the SvelteKit app.

   **nginx** (in the `server { }` block of www.tgdrives.cz, above the `location /` that proxies to the app):

   ```nginx
   location = /docs { return 301 /docs/; }

   # /docs/ -> /docs/cs/ for Czech/Slovak browsers, /docs/en/ for everyone else
   # (put the map {} block at http level, outside server {})
   #   map $http_accept_language $docs_lang { default en; ~*^(cs|sk) cs; }
   location = /docs/ { return 302 /docs/$docs_lang/; }

   location /docs/ {
       root /var/www/tgdrives-docs;              # files are in /var/www/tgdrives-docs/docs/
       index index.html;
       try_files $uri $uri/ =404;                # /docs/cs/TGZ/x/param -> param/ -> param/index.html
       error_page 404 /docs/en/404.html;

       location /docs/cs/ {
           try_files $uri $uri/ =404;
           error_page 404 /docs/cs/404.html;
       }
       location ~* \.(webp|png|jpe?g|gif|svg|mp4|woff2?|ttf|css|js)$ {
           expires 30d;
           add_header Cache-Control "public";
       }
   }
   ```

   **Apache:**

   ```apache
   ProxyPass /docs !                             # before the ProxyPass / ... line of the app
   RewriteEngine On                              # /docs/ -> language by browser setting
   RewriteCond %{HTTP:Accept-Language} ^(cs|sk) [NC]
   RewriteRule ^/docs/?$ /docs/cs/ [R=302,L]
   RewriteRule ^/docs/?$ /docs/en/ [R=302,L]
   Alias /docs /var/www/tgdrives-docs/docs
   <Directory /var/www/tgdrives-docs/docs>
       Options -Indexes
       DirectoryIndex index.html
       Require all granted
       ErrorDocument 404 /docs/en/404.html
   </Directory>
   <LocationMatch "^/docs/cs/">
       ErrorDocument 404 /docs/cs/404.html
   </LocationMatch>
   ```

4. **robots.txt.** Add this line to the main site's `https://www.tgdrives.cz/robots.txt`:

   ```
   Sitemap: https://www.tgdrives.cz/docs/sitemap.xml
   ```

## Why not GitHub Pages for the live site

GitHub Pages can use a custom **subdomain** (`docs.tgdrives.cz`) or an **apex** domain, but not a
folder of another site (`www.tgdrives.cz/docs`). Serving `/docs` from GitHub would only work if
the whole `www.tgdrives.cz` pointed to GitHub, which would take the main website off the company
server. So the live manual is uploaded to the company server by `deploy.yml`; GitHub Pages is used
only for the noindex test copy and for redirecting the old `tgd-hw.github.io/tgmanGH` address.

**Firewall:** GitHub-hosted runners connect from changing Azure IP ranges (listed under `actions` in
https://api.github.com/meta). If the server only accepts SSH from known addresses, use a
self-hosted runner inside the company network instead (change `runs-on:` in `deploy.yml`), or
let the server pull the built site.

**Last-modified dates:** the workflows check out the full git history (`fetch-depth: 0`); the
sitemaps take each page's `<lastmod>` from the newest commit of the page or of any snippet it includes.

## 2. GitHub (one time)

1. **Secrets and switch.** Add them under repository *Settings → Secrets and variables → Actions*. Also add the **variable** `DOCS_SERVER_DEPLOY` = `true`; without it, `deploy.yml` does nothing, so test copies of the repository never upload anywhere.

   | Secret | Value |
   |---|---|
   | `DOCS_SSH_HOST` | server name or IP |
   | `DOCS_SSH_USER` | `docs-deploy` |
   | `DOCS_SSH_KEY` | content of `docs_deploy_key` (the private key) |
   | `DOCS_SSH_KNOWN_HOSTS` | output of `ssh-keyscan -p 22 <host>` |
   | `DOCS_SSH_PATH` | `/var/www/tgdrives-docs/docs` |
   | `DOCS_SSH_PORT` | only if SSH is not on port 22 |

2. **Old workflows.** Delete `.github/workflows/ci.yml`; it ran `mkdocs gh-deploy`. `deploy.yml` replaces it.

3. **First deploy.** Push to `main`, or run *Actions → deploy docs → Run workflow*. The first upload is about 660 MB; later runs send only the files that changed (`rsync --checksum`).

## Test copy on GitHub Pages

`.github/workflows/pages-preview.yml` publishes the same site at `https://<owner>.github.io/<repo>/docs/cs/…` and `…/docs/en/…`. Every page is marked `noindex`, so the copy never competes with the real site.

Use a separate repository, because the tgmanGH repository's Pages still serves the live manual. In that repository:

1. Set *Pages → Source* to **GitHub Actions**.
2. Add the variable `DOCS_PAGES_PREVIEW` = `true`.

To build the same thing locally:

```
python tools/site.py build --base-url https://tgd-hw.github.io/<repo>/docs/ --noindex
```

## 3. Old address tgd-hw.github.io/tgmanGH (once the new site works)

1. Set *Settings → Pages → Source* to **GitHub Actions**.
2. Run *Actions → redirect old site → Run workflow*.

   Every old URL then forwards to its new address: about 2,000 pages, each with a `rel=canonical` to the new URL plus an instant redirect. Old pages that no longer exist forward to the language home page. Search engines move the ranking over, and old links in PDFs, e-mails and forums keep working.

## 4. Search engines

- **Google Search Console:** add `https://www.tgdrives.cz/` (or the existing property), then submit `https://www.tgdrives.cz/docs/sitemap.xml`.
- **Seznam Webmaster:** the site already has a verification tag. Submit the same sitemap there.
- **What every page carries:**
  - its own `<title>` (`Parametry – TGZ-D-48-13/26-UNI | TG Drives`)
  - a meta description (first paragraph or first table rows of the page)
  - a canonical URL
  - `hreflang` links to the other language plus `x-default` (English)
  - Open Graph tags

  An author can override the title or the description of a page in its front matter:

  ```markdown
  ---
  title: Napájení TGZ-D-48-13/26
  description: Zapojení napájení řídicí a výkonové části servozesilovače TGZ-D-48-13/26.
  ---
  ```
