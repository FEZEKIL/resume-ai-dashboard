# TODO

- [x] Pin `huggingface_hub<0.24` in `requirements.txt` to fix `cached_download` ImportError.
- [ ] Add ATS skill matching:
  - [ ] Implement `skill_gap(resume_text)` (and critical-skills extraction) in `utils.py` or `app.py`.
  - [ ] Use `calculate_match_score(matched, missing)` in the Streamlit candidate loop.
- [x] Update Streamlit UI to show Match Score + matched/missing skills.
- [x] Run `streamlit run app.py` sanity check.


