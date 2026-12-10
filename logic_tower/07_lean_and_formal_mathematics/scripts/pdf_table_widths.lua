-- PDFの文章中心の表に幅を割り当て、長い日本語セルを折り返す。
function Table(t)
  if not FORMAT:match("latex") then return nil end
  local n = #t.colspecs
  if n ~= 2 and n ~= 3 then return nil end
  local head = t.head.rows[1]
  if not head or #head.cells ~= n then return nil end
  local lengths = {}
  for i=1,n do lengths[i]=0 end
  for _, body in ipairs(t.bodies) do
    for _, row in ipairs(body.body) do
      for i, cell in ipairs(row.cells) do
        if i<=n then
          local s=pandoc.utils.stringify(cell.contents)
          lengths[i]=math.max(lengths[i],utf8.len(s) or #s)
        end
      end
    end
  end
  local total=0
  local weights={}
  for i=1,n do
    weights[i]=math.max(0.3,math.sqrt(math.min(lengths[i],100)/100))
    total=total+weights[i]
  end
  local spec={}
  for i=1,n do spec[i]={t.colspecs[i][1],weights[i]/total} end
  t.colspecs=spec
  return t
end
