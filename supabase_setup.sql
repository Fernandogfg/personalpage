-- Execute este SQL no Supabase SQL Editor (https://supabase.com/dashboard)
-- Ele cria a função que o dashboard usa para monitorar o uso do banco.
-- Troque <ID_DO_DONO> pelo id do seu usuário em Authentication > Users.
-- (Já aplicado em 24/12/2026.)
--
-- Roda com as permissões de quem chama (SECURITY INVOKER) e só responde ao dono.
-- Conta as linhas de verdade, porque a estatística do Postgres (n_live_tup)
-- pode ficar desatualizada e mostrar 0.

CREATE OR REPLACE FUNCTION public.get_db_stats()
RETURNS json
LANGUAGE plpgsql
SECURITY INVOKER
SET search_path TO 'public', 'pg_catalog'
AS $$
DECLARE
  t record;
  n bigint;
  total bigint := 0;
  tables_json json[] := '{}';
BEGIN
  IF (SELECT auth.uid()) IS DISTINCT FROM '<ID_DO_DONO>'::uuid THEN
    RAISE EXCEPTION 'not allowed' USING ERRCODE = '42501';
  END IF;

  FOR t IN
    SELECT tablename,
           pg_total_relation_size(format('%I.%I', schemaname, tablename)) AS total_size
    FROM pg_tables
    WHERE schemaname = 'public'
    ORDER BY 2 DESC
  LOOP
    EXECUTE format('SELECT count(*) FROM public.%I', t.tablename) INTO n;
    total := total + n;
    tables_json := tables_json || json_build_object('name', t.tablename, 'row_count', n, 'total_size', t.total_size);
  END LOOP;

  RETURN json_build_object(
    'db_size_bytes', pg_database_size(current_database()),
    'table_count', coalesce(array_length(tables_json, 1), 0),
    'total_rows', total,
    'index_size_bytes', (
      SELECT COALESCE(sum(pg_indexes_size(format('%I.%I', schemaname, tablename))), 0)
      FROM pg_tables WHERE schemaname = 'public'
    ),
    'tables', array_to_json(tables_json)
  );
END;
$$;

REVOKE EXECUTE ON FUNCTION public.get_db_stats() FROM public, anon;
GRANT EXECUTE ON FUNCTION public.get_db_stats() TO authenticated;
