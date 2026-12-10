-- A5のPDFで用紙外候補が検出された3列表だけを折り返し列にする。
-- HTMLや他の表・数値列の配置は変更しない。
local widths = {
  ["観察軸|問い|会話に与える影響"] = {0.22, 0.39, 0.39},
  ["材料の所在|何を拾うか|注意点"] = {0.27, 0.36, 0.37},
  ["目的|材料|自分からできる行動"] = {0.22, 0.35, 0.43},
  ["場面|選びやすい材料|避けたいこと"] = {0.27, 0.37, 0.36}
}
function Table(t)
  if not FORMAT:match("latex") or #t.colspecs ~= 3 then return nil end
  local head = t.head.rows[1]
  if not head or #head.cells ~= 3 then return nil end
  local headers = {}
  for i = 1, 3 do
    headers[i] = pandoc.utils.stringify(head.cells[i].contents)
  end
  local w = widths[table.concat(headers, "|")]
  if not w then return nil end
  local spec = {}
  for i = 1, 3 do spec[i] = {t.colspecs[i][1], w[i]} end
  t.colspecs = spec
  return t
end
