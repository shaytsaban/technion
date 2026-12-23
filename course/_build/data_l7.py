# Meeting 7: the booking data of the bistro (fictional). Two new tables beside the six of the bistro, and the rule that keeps one table for one party.
GUESTS_T = """CREATE TABLE guests (
  phone VARCHAR(15) PRIMARY KEY,
  guest_name VARCHAR(40) NOT NULL
);"""
RES_T = """CREATE TABLE reservations (
  reservation_id INTEGER PRIMARY KEY,
  table_no INTEGER NOT NULL,
  phone VARCHAR(15) NOT NULL,
  res_date DATE NOT NULL,
  slot VARCHAR(5) NOT NULL CHECK (slot IN ('19:00', '21:00')),
  party_size INTEGER NOT NULL CHECK (party_size BETWEEN 1 AND 8),
  status VARCHAR(10) NOT NULL DEFAULT 'פעילה',
  request_id VARCHAR(12) UNIQUE,
  FOREIGN KEY (table_no) REFERENCES dining_tables(table_no),
  FOREIGN KEY (phone) REFERENCES guests(phone)
);"""
GUESTS_D = "INSERT INTO guests VALUES ('050-0000101', 'תמר'), ('052-0000102', 'עידו'), ('054-0000103', 'רות');"
RES_D = """INSERT INTO reservations (reservation_id, table_no, phone, res_date, slot, party_size) VALUES
  (1, 2, '050-0000101', '2027-01-14', '19:00', 2),
  (2, 4, '052-0000102', '2027-01-14', '19:00', 4),
  (3, 6, '054-0000103', '2027-01-14', '19:00', 5);"""
LOCK = """CREATE UNIQUE INDEX one_booking
  ON reservations (table_no, res_date, slot)
  WHERE status = 'פעילה';"""
RES_ALL = '\n'.join([GUESTS_T, RES_T, GUESTS_D, RES_D])
FREE_Q = lambda n, slot='19:00': f"""SELECT table_no FROM dining_tables
WHERE seats >= {n}
  AND table_no NOT IN (SELECT table_no FROM reservations
    WHERE res_date = '2027-01-14' AND slot = '{slot}' AND status = 'פעילה')
ORDER BY seats LIMIT 1;"""
