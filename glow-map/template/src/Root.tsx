import React from 'react';
import {Composition} from 'remotion';
import {GlowMap} from './GlowMap';
export const Root: React.FC = () => (
  <Composition id="GlowMap" component={GlowMap} durationInFrames={330} fps={30} width={1080} height={1920} />
);
