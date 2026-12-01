import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('catalog',ROOT/'scripts/build.py')
catalog=importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)

class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.projects=json.loads((ROOT/'projects.json').read_text())

    def test_registry_is_valid_and_output_is_deterministic(self):
        catalog.validate(self.projects)
        self.assertEqual(catalog.render(self.projects),catalog.render(copy.deepcopy(self.projects)))

    def test_every_project_is_discoverable_and_links_to_evidence(self):
        output=catalog.render(self.projects)
        for p in self.projects:
            self.assertIn(catalog.repo_url(p),output['CATALOG.md'])
            for key in ('architecture','decisions','portfolio'):
                self.assertIn(catalog.file_url(p,key),output['CATALOG.md'])
            self.assertIn(catalog.image_url(p),output['CATALOG.md'])
        # Every registered project is visible directly on the profile, exactly once.
        for p in self.projects:
            self.assertEqual(output['README.md'].count(f"[{p['title']}]({catalog.repo_url(p)})"),1)

    def test_each_project_has_honest_demo_and_hosting_links(self):
        output=catalog.render(self.projects)
        for project in self.projects:
            self.assertIn(catalog.file_url(project,'deployment'),output['CATALOG.md'])
            self.assertIn(project['demo_status'],output['CATALOG.md'])
            self.assertIn(project['demo_kind'],('Interactive app','Recorded results','Native tool'))
            if 'live_demo' in project:
                self.assertIn(project['live_demo'],output['CATALOG.md'])
        broken=copy.deepcopy(self.projects)
        del broken[0]['deployment']
        with self.assertRaises(ValueError):catalog.validate(broken)

    def test_rejects_case_insensitive_duplicates(self):
        self.projects.append(copy.deepcopy(self.projects[0]))
        self.projects[-1]['repo']=self.projects[0]['repo'].upper()
        with self.assertRaises(ValueError):catalog.validate(self.projects)

    def test_rejects_unsafe_markdown_and_path_injection(self):
        for key,value in [('summary','unsafe | table'),('title','<script>'),('image','../secret.png'),('portfolio','https://elsewhere.example/file'),('repo','a/b')]:
            with self.subTest(key=key):
                projects=copy.deepcopy(self.projects);projects[0][key]=value
                with self.assertRaises(ValueError):catalog.validate(projects)

    def test_rejects_duplicate_or_out_of_range_featured_slots(self):
        for rank in (self.projects[0]['featured'],7,True):
            projects=copy.deepcopy(self.projects);projects[-1]['featured']=rank
            with self.assertRaises(ValueError):catalog.validate(projects)

    def test_rejects_missing_fields_and_unexpected_keys(self):
        for mutation in ('missing','extra'):
            projects=copy.deepcopy(self.projects)
            if mutation=='missing':del projects[0]['ownership']
            else:projects[0]['secret_token']='never a valid field'
            with self.assertRaises(ValueError):catalog.validate(projects)

    def test_rejects_non_https_or_credential_urls(self):
        for url in ('http://example.com','https://user:pass@example.com','https://example.com/"oops'):
            projects=copy.deepcopy(self.projects);projects[0]['live_demo']=url
            with self.assertRaises(ValueError):catalog.validate(projects)

    def test_all_categories_have_anchor_targets(self):
        output=catalog.render(self.projects)['CATALOG.md']
        for category in catalog.CATEGORIES:self.assertIn('## '+category,output)

if __name__=='__main__':unittest.main()
