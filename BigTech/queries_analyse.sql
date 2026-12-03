-- Numérotation des séances de bourse de chaque ticker
WITH prix_num AS (
    SELECT
        ticker, date, cloture,
        ROW_NUMBER() OVER (PARTITION BY ticker ORDER BY date) AS nb
    FROM prix
),
-- Premier jour de bourse (jour 0) de chaque annonce
annonces AS (
    SELECT
        e.company,
        e.ticker,
        e.date AS date_annonce,
        MIN(p.date) AS jour_0
    FROM evenements e
    JOIN prix p
        ON e.ticker = p.ticker
       AND p.date >= e.date
    GROUP BY e.company, e.ticker, e.date
)
-- Cours de référence (J-1), puis J+1, J+5 et J+30 séances après le jour 0
SELECT
    a.company,
    a.ticker,
    a.date_annonce,
    a.jour_0,
    n.nb AS n0,
    r.cloture   AS cloture_ref,
    j1.cloture  AS cloture_j1,
    j5.cloture  AS cloture_j5,
    j30.cloture AS cloture_j30
FROM annonces a
JOIN prix_num n
    ON a.ticker = n.ticker
   AND a.jour_0 = n.date
LEFT JOIN prix_num r
    ON r.ticker = n.ticker AND r.nb = n.nb - 1
LEFT JOIN prix_num j1
    ON j1.ticker = n.ticker AND j1.nb = n.nb + 1
LEFT JOIN prix_num j5
    ON j5.ticker = n.ticker AND j5.nb = n.nb + 5
LEFT JOIN prix_num j30
    ON j30.ticker = n.ticker AND j30.nb = n.nb + 30
ORDER BY a.ticker, a.date_annonce;