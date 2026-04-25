import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const docsCollection = defineCollection({
  loader: glob({
    pattern: ['정처산기/**/*.md', '독학사/**/*.md'],
    base: './src/content/docs',
  }),
  schema: z.object({
    title: z.string(),
    subject: z.enum(['정처산기', '독학사']),
    track: z.enum([
      '필기',
      '실기',
      '3단계',
      '4단계',
      '전공심화(3과정)',
      '학위취득종합(4과정)',
    ]),
    과목: z.string().optional(),
    과목번호: z.number().optional(),
    대영역: z.string().optional(),
    대영역번호: z.number().optional(),
    중영역: z.string().optional(),
    중영역번호: z.number().optional(),
    세부번호: z.number().optional(),
    세부명: z.string().optional(),
    세세번호: z.number().optional(),
    세세명: z.string().optional(),
    slug: z.string().optional(),
    outline_path: z.string().optional(),
    prev: z.string().nullable().optional(),
    next: z.string().nullable().optional(),
    related: z.array(z.string()).default([]),
    related_pilgi: z.array(z.string()).default([]),
    related_jeongcheosangi: z.array(z.string()).default([]),
    est_read_min: z.number().optional(),
    word_count_target: z.number().optional(),
    tags: z.array(z.string()).default([]),
    status: z.enum(['generated', 'outline', 'draft']).optional(),
    generated_by: z.string().optional(),
    generated_at: z.string().optional(),
    // 독학사 출제기준 files
    level: z.string().optional(),
    major: z.string().optional(),
    source: z
      .object({
        file: z.string(),
        pages: z.tuple([z.number(), z.number()]).optional(),
      })
      .optional(),
    updated_at: z.string().optional(),
    // 실기 file
    검정방법: z.string().optional(),
    시험시간: z.string().optional(),
    적용기간: z.string().optional(),
  }),
});

export const collections = {
  docs: docsCollection,
};
