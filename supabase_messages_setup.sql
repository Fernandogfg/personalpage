-- Segurança da tabela de mensagens do formulário (já aplicado em 21/12/2026).
-- Troque <ID_DO_DONO> pelo id do seu usuário em Authentication > Users.

ALTER TABLE public.messages ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON public.messages FROM authenticated;
GRANT INSERT, SELECT, DELETE ON public.messages TO authenticated;

-- Qualquer visitante pode enviar, com limite de tamanho
CREATE POLICY "Anyone can send a contact message"
  ON public.messages FOR INSERT TO anon, authenticated
  WITH CHECK (
    char_length(name) BETWEEN 1 AND 200
    AND char_length(email) BETWEEN 3 AND 320
    AND char_length(coalesce(project, '')) <= 5000
    AND char_length(coalesce(budget, '')) <= 200
    AND char_length(coalesce(message, '')) <= 5000
  );

-- Só o dono lê e apaga
CREATE POLICY "Owner can read messages"
  ON public.messages FOR SELECT TO authenticated
  USING ((SELECT auth.uid()) = '<ID_DO_DONO>'::uuid);

CREATE POLICY "Owner can delete messages"
  ON public.messages FOR DELETE TO authenticated
  USING ((SELECT auth.uid()) = '<ID_DO_DONO>'::uuid);

REVOKE EXECUTE ON FUNCTION public.get_db_stats() FROM public, anon;
GRANT EXECUTE ON FUNCTION public.get_db_stats() TO authenticated;
ALTER FUNCTION public.get_db_stats() SET search_path = public, pg_catalog;
ALTER FUNCTION public.update_updated_at() SET search_path = public, pg_catalog;
