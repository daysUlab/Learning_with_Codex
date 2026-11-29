-- A5の日本語PDFで列が自然幅のまま用紙外へ出るのを防ぐ。
-- HTMLのテーブルや原稿・図版の内容は変更しない。
function Table(t)
  if not FORMAT:match("latex") then return nil end
  local n = #t.colspecs
  if n < 2 then return nil end
  local widths = {}
  if n == 2 then
    widths = {0.40, 0.60}
  elseif n == 3 then
    widths = {0.27, 0.46, 0.27}
  else
    for i = 1, n do widths[i] = 1/n end
  end
  local specs = {}
  for i, spec in ipairs(t.colspecs) do
    specs[i] = {spec[1], widths[i]}
  end
  t.colspecs = specs
  return t
end
