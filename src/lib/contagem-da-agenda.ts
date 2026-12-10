export function contagemDaAgenda(total: number) {
  if (total === 0) return 'Nenhuma data anunciada no momento';
  return total === 1 ? '1 data pela frente' : `${total} datas pela frente`;
}
