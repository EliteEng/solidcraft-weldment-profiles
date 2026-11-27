// Paste at the end of SolidCraft's crates/ui-egui/src/frame_personal.rs (a build with profile
// folders), run as docs/checking.md says, then remove it again. See tools/compare_solidcraft.py.

#[cfg(test)]
mod library_confirmation {
    //! Temporary (not committed): reads the weldment profile library the way the app does and
    //! builds every profile in SolidCraft, writing what SolidCraft makes of each to a CSV.
    use super::*;
    use solidcraft_engine::doc::frame_library::LibrarySection;

    #[test]
    fn zz_confirm_weldment_profile_library() {
        let lib = std::env::var("PROFILE_LIBRARY").unwrap_or_default();
        let out = std::env::var("PROFILE_REPORT").unwrap_or_default();
        if lib.is_empty() || out.is_empty() {
            return;
        }
        let scan = scan_folders(&[lib.clone()], None);
        let mut csv = String::from("name,category,area_mm2,mass_kg_m,ixx_mm4,iyy_mm4,member_volume_mm3,error\n");
        for f in &scan.folders {
            eprintln!("folder {} read {} profiles, error {:?}", f.path, f.profiles, f.error);
        }
        for s in &scan.skipped {
            eprintln!("skipped {s:?}");
        }
        for located in &scan.entries {
            let e = &located.entry;
            let LibrarySection::BuiltIn { profile } = &e.section else {
                csv.push_str(&format!("{},{},,,,,,not built-in\n", e.name, e.category.join("/")));
                continue;
            };
            let profile = serde_json::to_value(profile).unwrap();
            let mut s = solidcraft_engine::Session::default();
            let props = s.execute("frame.profile.properties", &json!({"profile": profile, "density": 7850}));
            let built = (|| -> Result<f64, String> {
                s.execute("sketch.create", &json!({"plane": "XY", "name": "S"})).map_err(|e| e.to_string())?;
                s.execute("sketch.line", &json!({"points": [[0, 0], [1000, 0]], "ids": ["l1"]})).map_err(|e| e.to_string())?;
                s.execute("sketch.finish", &json!({})).map_err(|e| e.to_string())?;
                s.execute("frame.member", &json!({"sketch": "S", "lines": ["l1"], "profile": profile})).map_err(|e| e.to_string())?;
                let m = s.execute("inspect.measure", &json!({})).map_err(|e| e.to_string())?;
                let bodies = m["bodies"].as_array().cloned().unwrap_or_default();
                if bodies.len() != 1 {
                    return Err(format!("{} bodies", bodies.len()));
                }
                bodies[0]["volume_mm3"].as_f64().ok_or_else(|| "no volume".to_string())
            })();
            let (area, mass, ixx, iyy, mut err) = match &props {
                Ok(p) => (p["area"].as_f64(), p["mass_per_m"].as_f64(), p["ixx"].as_f64(), p["iyy"].as_f64(), String::new()),
                Err(e) => (None, None, None, None, format!("properties: {e}")),
            };
            let vol = match built {
                Ok(v) => Some(v),
                Err(e) => {
                    err.push_str(&format!(" member: {e}"));
                    None
                }
            };
            let f = |v: Option<f64>| v.map(|x| format!("{x}")).unwrap_or_default();
            csv.push_str(&format!(
                "{},{},{},{},{},{},{},{}\n",
                e.name,
                e.category.join("/"),
                f(area),
                f(mass),
                f(ixx),
                f(iyy),
                f(vol),
                err.replace(',', ";").trim()
            ));
        }
        std::fs::write(&out, csv).unwrap();
        eprintln!("{} profiles read, {} skipped", scan.entries.len(), scan.skipped.len());
    }
}
