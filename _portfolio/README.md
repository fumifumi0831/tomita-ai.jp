# サイト更新手順

リポジトリ直下で python3 _portfolio/build.py を実行すると10ページが生成されます。生成結果もコミットします。

- トップ・講座・活動記事・共通ヘッダーとフッターは build.py、全体のデザインはルートの style.css を編集します。旧 template.html と interests.json は旧版の参照用で、現行ビルドでは読みません。
- 実績一覧は works.json の type 別に絞り込めます。論文とIAHRの情報は研究ページにも反映します。個別記事は detail で作り、トップの news に追加します。
- 講座案内は ai-for-families.pdf とその見本 leaflet.png を一緒に差し替えます。教育ページの #leaflet から参照します。
- 補助金は subsidy-template.html と data/subsidies.json を使用します。制度情報の更新日は JSON の updated で管理します。データだけ更新する場合は再生成不要です。
- 確認はルートで python3 -m http.server 8000 を実行し、ページ遷移、PDF表示と保存、実績の絞り込み、補助金検索を試してください。
