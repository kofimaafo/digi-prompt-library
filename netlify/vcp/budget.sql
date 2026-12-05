-- Run once on a NEW dedicated primary database. Never reset on redeploy.
BEGIN IMMEDIATE;
CREATE TABLE vcp_meter(id INTEGER PRIMARY KEY CHECK(id=1), spent INTEGER NOT NULL, minute INTEGER NOT NULL, hits INTEGER NOT NULL);
INSERT INTO vcp_meter VALUES(1,0,0,0);
CREATE TABLE vcp_clients(client TEXT PRIMARY KEY, minute INTEGER NOT NULL, hits INTEGER NOT NULL);
CREATE VIEW vcp_reserve(client,cost,cap,rate,global_rate) AS SELECT NULL,NULL,NULL,NULL,NULL WHERE 0;
CREATE TRIGGER vcp_charge INSTEAD OF INSERT ON vcp_reserve BEGIN
  SELECT CASE WHEN NOT EXISTS(SELECT 1 FROM vcp_meter WHERE id=1) THEN RAISE(ABORT,'vcp_meter_missing') END;
  SELECT CASE WHEN EXISTS(SELECT 1 FROM vcp_meter WHERE spent + NEW.cost > NEW.cap OR (minute=unixepoch()/60 AND hits>=NEW.global_rate)) THEN RAISE(ABORT,'vcp_limit') END;
  SELECT CASE WHEN EXISTS(SELECT 1 FROM vcp_clients WHERE client=NEW.client AND minute=unixepoch()/60 AND hits>=NEW.rate) THEN RAISE(ABORT,'vcp_limit') END;
  DELETE FROM vcp_clients WHERE minute<>unixepoch()/60;
  INSERT INTO vcp_clients VALUES(NEW.client,unixepoch()/60,1) ON CONFLICT(client) DO UPDATE SET hits=hits+1;
  UPDATE vcp_meter SET spent=spent+NEW.cost, hits=CASE WHEN minute=unixepoch()/60 THEN hits+1 ELSE 1 END, minute=unixepoch()/60 WHERE id=1;
END;
COMMIT;
