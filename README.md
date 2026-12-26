# Mind-Mind Apps — SideStore & BariStore Source

Henkilökohtainen lähde **CALI**-sovellukselle ja tuleville omille iOS-apeille.

## Lisää SideStoreen tai BariStoreen

Lisää tämä URL lähteeksi:

```
https://raw.githubusercontent.com/mind-mind-ai/sidestore-source/main/apps.json
```

## Käyttöönotto (kertaluonteinen)

1. Luo julkinen GitHub-repo `mind-mind-ai/sidestore-source`.
2. Puske tämä kansio sinne:
   ```sh
   git remote add origin https://github.com/mind-mind-ai/sidestore-source.git
   git push -u origin main
   ```
3. Luo GitHubissa Fine-grained Personal Access Token (PAT), jolla on **Contents: Read & Write** -oikeus `mind-mind-ai/sidestore-source`-repoon, ja lisää se `cali-ios-clean`-repon Secrets-asetuksiin nimellä `SOURCE_REPO_TOKEN`.
4. Kun pusket muutoksen `cali-ios-clean`-repon `main`-haaraan, GitHub Actions:
   - rakentaa `CALI.ipa`:n,
   - julkaisee sen `sidestore-source`-repon Releaseen,
   - päivittää `apps.json`-tiedoston automaattisesti.
5. SideStore / BariStore näyttää uuden päivityksen heti ja päivittää sovelluksen yhdellä napautuksella.

## Uuden tulevan sovelluksen lisääminen

Lisää uuden sovelluksen `build-ipa.yml`-tiedostoon sama julkaisuvaihe (vaihda vain `APP_NAME`, `BUNDLE_ID`, `IPA_PATH` ja lisää `SOURCE_REPO_TOKEN`-secret). `scripts/update_source.py` lisää uuden sovelluksen `apps.json`:iin automaattisesti.
