-- Batch 1 setup: run once in Supabase -> SQL Editor.

-- 1) Saved survival estimates (private to each user)
create table if not exists public.survival_history (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  created_at timestamptz not null default now(),
  age int not null,
  sex text not null,
  stage text not null,
  cancer_type text not null,
  p1 numeric not null,
  p3 numeric not null,
  p5 numeric not null
);

alter table public.survival_history enable row level security;

drop policy if exists "own history only" on public.survival_history;
create policy "own history only" on public.survival_history
  for all to authenticated
  using (auth.uid() = user_id) with check (auth.uid() = user_id);

grant select, insert, delete on public.survival_history to authenticated;

-- 2) "Delete my account": lets a logged-in user delete only their own account.
--    Their rows in the other tables are removed automatically (on delete cascade).
create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
begin
  if auth.uid() is null then
    raise exception 'not logged in';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;

revoke all on function public.delete_my_account() from public, anon, authenticated;
grant execute on function public.delete_my_account() to authenticated;
