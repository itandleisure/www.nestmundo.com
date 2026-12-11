-- Testgezinnen voor nestmundo.com/testgezin/
-- Eenmalig uitvoeren in Supabase: SQL Editor > New query > plakken > Run.
-- De website mag alleen nieuwe aanmeldingen toevoegen. Lezen kan alleen in het Supabase-dashboard.
-- Privacy: geen namen of geboortedata van kinderen, alleen leeftijdsgroepen; regio in plaats van adres.

create table if not exists public.testgezinnen (
  id           bigint generated always as identity primary key,
  aangemeld_op timestamptz not null default now(),
  email        text not null
               check (char_length(email) between 5 and 254 and email ~* '^[^@\s]+@[^@\s]+\.[^@\s]+$'),
  voornaam     text check (voornaam is null or char_length(voornaam) <= 80),
  fase         text check (fase is null or fase in ('nog-in-nl', 'korter-dan-1-jaar', 'langer-dan-1-jaar', 'anders')),
  regio        text check (regio is null or char_length(regio) <= 80),
  leeftijden   text[] not null
               check (cardinality(leeftijden) between 1 and 6
                      and leeftijden <@ array['0-2', '3-5', '6-7', '8-9', '10-12', '13+']),
  zorg         text check (zorg is null or char_length(zorg) <= 600),
  gesprek      boolean not null default false,
  bron         text check (bron is null or char_length(bron) <= 200),
  toestemming  boolean not null check (toestemming)
);

-- Elk e-mailadres maar een keer
create unique index if not exists testgezinnen_email_uniek on public.testgezinnen (lower(email));

-- Beveiliging: alleen toevoegen, niet lezen, wijzigen of verwijderen via de website
alter table public.testgezinnen enable row level security;

revoke all on public.testgezinnen from anon, authenticated;
grant insert on public.testgezinnen to anon;

drop policy if exists "website mag testgezin aanmelden" on public.testgezinnen;
create policy "website mag testgezin aanmelden"
  on public.testgezinnen for insert
  to anon
  with check (toestemming);

-- Overzicht (alleen in het dashboard):
-- select aangemeld_op, voornaam, email, fase, regio, leeftijden, zorg, gesprek from public.testgezinnen order by aangemeld_op;
-- Na de testperiode opruimen (gezinnen die niet willen blijven):
-- delete from public.testgezinnen where email = '...';
