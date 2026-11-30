-- A5の記号集で説明列を広く取る。既存の章内表は変更しない。
function Table(t)
  if not FORMAT:match("latex") or #t.colspecs ~= 2 then return nil end
  local head = t.head.rows[1]
  if not head or pandoc.utils.stringify(head.cells[1].contents) ~= "記号" then return nil end
  t.colspecs = {{t.colspecs[1][1], 0.23}, {t.colspecs[2][1], 0.77}}
  return t
end
