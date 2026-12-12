-- Wachtlijst voor nestmundo.com
-- Eenmalig uitvoeren in Supabase: SQL Editor > New query > plakken > Run.
-- De website mag alleen nieuwe aanmeldingen toevoegen. Lezen kan alleen in het Supabase-dashboard.

create table if not exists public.wachtlijst (
  id           bigint generated always as identity primary key,
  aangemeld_op timestamptz not null default now(),
  email        text not null
               check (char_length(email) between 5 and 254 and email ~* '^[^@\s]+@[^@\s]+\.[^@\s]+$'),
  voornaam     text check (voornaam is null or char_length(voornaam) <= 80),
  soort        text not null default 'wachtlijst' check (soort in ('founder', 'wachtlijst')),
  verhuisplan  text check (verhuisplan is null or verhuisplan in
                 ('binnen-6-maanden', '6-12-maanden', 'later', 'al-verhuisd', 'niet-verhuizen')),
  regio        text check (regio is null or char_length(regio) <= 80),
  kinderen     smallint check (kinderen is null or kinderen between 0 and 12),
  taal         text not null default 'nl' check (taal in ('nl', 'en', 'es', 'de')),
  bron         text check (bron is null or char_length(bron) <= 200),
  toestemming  boolean not null check (toestemming)
);

-- Elk e-mailadres maar een keer
create unique index if not exists wachtlijst_email_uniek on public.wachtlijst (lower(email));

-- Beveiliging: alleen toevoegen, niet lezen, wijzigen of verwijderen via de website
alter table public.wachtlijst enable row level security;

revoke all on public.wachtlijst from anon, authenticated;
grant insert on public.wachtlijst to anon;

drop policy if exists "website mag aanmelden" on public.wachtlijst;
create policy "website mag aanmelden"
  on public.wachtlijst for insert
  to anon
  with check (toestemming);

-- Handig overzicht (alleen zichtbaar in het dashboard):
-- select soort, count(*) from public.wachtlijst group by soort;
