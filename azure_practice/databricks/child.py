# Databricks notebook source
import json
dbutils.widgets.text('processing_date','')
dbutils.widgets.text('row_count','')
dbutils.notebook.exit(json.dumps({'processing_date':dbutils.widgets.get('processing_date'),'row_count':dbutils.widgets.get('row_count')}))
