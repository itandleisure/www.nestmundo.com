-- Eenmalig uitvoeren in Supabase (SQL Editor): de wachtlijst accepteert ook Duits ('de').
-- Tot dit is uitgevoerd bewaart de Duitse website aanmeldingen met taal 'en' en 'taal:de' in de kolom bron.
alter table public.wachtlijst drop constraint if exists wachtlijst_taal_check;
alter table public.wachtlijst add constraint wachtlijst_taal_check check (taal in ('nl', 'en', 'es', 'de'));
